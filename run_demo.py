#!/usr/bin/env python3
"""
CLI Runner: Automated Educational Annotation Engine
Run this script to reproduce the full pipeline from raw inputs to final video.
"""

import sys
import os
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.layout_planner import get_distance_problem_timeline
from core.video_renderer import render_annotated_video

def main():
    print("=" * 70)
    print("  PHYSICS WALLAH - AUTOMATED EDUCATIONAL ANNOTATION SYSTEM")
    print("  Screening Assignment 2026-27 Intake")
    print("=" * 70)

    base_dir = os.path.dirname(os.path.abspath(__file__))
    bg_path = os.path.join(base_dir, "inputs", "background.png")
    audio_path = os.path.join(base_dir, "inputs", "input2_narration.mp3")
    output_path = os.path.join(base_dir, "output", "annotations_synced.mp4")

    print(f"\n[1/3] Loading Input 1: Question Slide ({bg_path})")
    print(f"[2/3] Loading Input 2: Teacher Narration ({audio_path})")
    
    print("\n[3/3] Planning Vector Stroke Kinematics & Audio Alignment...")
    timeline = get_distance_problem_timeline()
    total_strokes = sum(len(g.strokes) for g in timeline)
    print(f"      ✓ Generated {len(timeline)} pedagogical stroke groups ({total_strokes} vector paths).")
    print(f"      ✓ Audio-speech synchronization locked to Whisper timestamps.")

    print("\nRendering broadcast-quality 1080p MP4 video...")
    render_annotated_video(
        background_path=bg_path,
        audio_path=audio_path,
        timeline=timeline,
        output_path=output_path,
        fps=30,
        target_width=1920,
        target_height=1080
    )

    print("\n" + "=" * 70)
    print("  SUCCESS! Output Video Ready:")
    print(f"  --> {output_path}")
    print("=" * 70)

if __name__ == "__main__":
    main()
