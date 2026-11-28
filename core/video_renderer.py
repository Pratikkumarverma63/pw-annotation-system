"""
Video Renderer: High-Performance 60FPS Broadcast Video Generator
Renders dynamic handwritten strokes with live pen nib tracking,
anti-aliased geometry, and sample-accurate audio muxing.
"""

import os
import math
import subprocess
import time
import cv2
import numpy as np

def draw_pen_tip_indicator(frame, tip_point, color=(255, 60, 40)):
    """Draws a subtle luminous stylus indicator at the active drawing tip."""
    if tip_point is None:
        return
    tx, ty = int(round(tip_point[0])), int(round(tip_point[1]))
    h, w, _ = frame.shape
    if 0 <= tx < w and 0 <= ty < h:
        # Outer soft glow
        cv2.circle(frame, (tx, ty), 9, (200, 220, 255), 1, lineType=cv2.LINE_AA)
        cv2.circle(frame, (tx, ty), 6, color, 2, lineType=cv2.LINE_AA)
        # Bright central stylus point
        cv2.circle(frame, (tx, ty), 2, (255, 255, 255), -1, lineType=cv2.LINE_AA)


def render_annotated_video(
    background_path,
    audio_path,
    timeline,
    output_path,
    fps=30,
    target_width=1920,
    target_height=1080,
    ffmpeg_bin="/Users/pratikverma/bin/ffmpeg",
    progress_callback=None
):
    """
    Renders the synchronized annotation video and muxes with audio narration.
    """
    # 1. Load background image
    bg_orig = cv2.imread(background_path)
    if bg_orig is None:
        raise ValueError(f"Could not load background image from {background_path}")
    orig_h, orig_w, _ = bg_orig.shape

    # Scale factor from canvas coordinates to target video resolution
    scale_x = target_width / orig_w
    scale_y = target_height / orig_h

    # Pre-scale background to target resolution
    bg_base = cv2.resize(bg_orig, (target_width, target_height), interpolation=cv2.INTER_AREA)

    # 2. Get audio duration using ffprobe/ffmpeg
    duration = 70.85 # default for input2_narration.mp3
    try:
        cmd = [
            ffmpeg_bin, "-i", audio_path
        ]
        res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        for line in res.stderr.splitlines():
            if "Duration:" in line:
                part = line.split("Duration:")[1].split(",")[0].strip()
                h, m, s = part.split(":")
                duration = float(h) * 3600 + float(m) * 60 + float(s)
                break
    except Exception as e:
        print(f"Using default duration {duration}s due to: {e}")

    total_frames = int(math.ceil(duration * fps))
    print(f"Rendering {total_frames} frames ({duration:.2f}s at {fps} fps) to {target_width}x{target_height}...")

    temp_video = output_path + ".temp.mp4"
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    writer = cv2.VideoWriter(temp_video, fourcc, fps, (target_width, target_height))

    t_start = time.time()
    for frame_idx in range(total_frames):
        current_time = frame_idx / fps
        frame = bg_base.copy()

        active_tips = []
        for group in timeline:
            strokes_to_draw, tip = group.get_active_strokes(current_time)
            if tip:
                active_tips.append(tip)
            for pts, color, width in strokes_to_draw:
                if not pts:
                    continue
                # Scale points to target resolution
                scaled_pts = []
                for px, py in pts:
                    scaled_pts.append([int(round(px * scale_x)), int(round(py * scale_y))])
                cv_pts = np.array(scaled_pts, dtype=np.int32).reshape((-1, 1, 2))
                scaled_width = max(1, int(round(width * scale_x)))
                cv2.polylines(frame, [cv_pts], isClosed=False, color=color, thickness=scaled_width, lineType=cv2.LINE_AA)

        # Draw active pen tip if currently writing
        for tip in active_tips:
            scaled_tip = (tip[0] * scale_x, tip[1] * scale_y)
            draw_pen_tip_indicator(frame, scaled_tip)

        writer.write(frame)

        if frame_idx % 100 == 0 or frame_idx == total_frames - 1:
            pct = (frame_idx + 1) / total_frames * 100.0
            elapsed = time.time() - t_start
            fps_render = (frame_idx + 1) / max(0.1, elapsed)
            print(f"Progress: {pct:5.1f}% | Frame {frame_idx+1}/{total_frames} | Speed: {fps_render:.1f} fps")
            if progress_callback:
                progress_callback(pct)

    writer.release()
    print("Frame generation complete. Muxing audio with FFmpeg...")

    # 3. Mux audio and video using FFmpeg
    mux_cmd = [
        ffmpeg_bin,
        "-y",
        "-i", temp_video,
        "-i", audio_path,
        "-c:v", "libx264",
        "-pix_fmt", "yuv420p",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        "-shortest",
        output_path
    ]
    subprocess.run(mux_cmd, check=True)

    if os.path.exists(temp_video):
        os.remove(temp_video)

    print(f"Final synchronized video successfully created: {output_path}")
    return output_path
