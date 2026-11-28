"""
AutoAnnotate-AI: Automated Educational Annotation System
Flask Web Server & Interactive Annotation Studio
"""

import os
import json
from flask import Flask, render_template, jsonify, send_file, request
from core.layout_planner import get_distance_problem_timeline
from core.video_renderer import render_annotated_video

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
INPUTS_DIR = os.path.join(BASE_DIR, "inputs")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/timeline")
def api_timeline():
    """Returns vector stroke groups and timestamps for the HTML5 canvas player."""
    timeline = get_distance_problem_timeline()
    data = []
    for group in timeline:
        group_data = {
            "name": group.name,
            "start_time": group.start_time,
            "end_time": group.end_time,
            "total_length": group.total_length,
            "strokes": []
        }
        for s in group.strokes:
            group_data["strokes"].append({
                "points": s.points,
                "color": s.color, # (B, G, R)
                "base_width": s.base_width,
                "total_length": s.total_length
            })
        data.append(group_data)
    return jsonify({"success": True, "timeline": data})

@app.route("/api/transcript")
def api_transcript():
    """Returns Whisper word-level transcription and segments."""
    transcript_path = os.path.join(INPUTS_DIR, "transcript.json")
    if os.path.exists(transcript_path):
        with open(transcript_path, "r") as f:
            data = json.load(f)
        return jsonify({"success": True, "transcript": data})
    return jsonify({"success": False, "error": "Transcript not found"}), 404

@app.route("/media/background")
def get_background():
    bg_path = os.path.join(INPUTS_DIR, "background.png")
    return send_file(bg_path, mimetype="image/png")

@app.route("/media/audio")
def get_audio():
    audio_path = os.path.join(INPUTS_DIR, "input2_narration.mp3")
    return send_file(audio_path, mimetype="audio/mpeg")

@app.route("/media/video")
def get_video():
    video_path = os.path.join(OUTPUT_DIR, "annotations_synced.mp4")
    return send_file(video_path, mimetype="video/mp4")

@app.route("/media/final_frame")
def get_final_frame():
    frame_path = os.path.join(OUTPUT_DIR, "final_annotated_frame.png")
    return send_file(frame_path, mimetype="image/png")

@app.route("/api/render_video", methods=["POST"])
def api_render():
    """Trigger background video re-rendering."""
    try:
        timeline = get_distance_problem_timeline()
        bg_path = os.path.join(INPUTS_DIR, "background.png")
        audio_path = os.path.join(INPUTS_DIR, "input2_narration.mp3")
        output_path = os.path.join(OUTPUT_DIR, "annotations_synced.mp4")
        render_annotated_video(bg_path, audio_path, timeline, output_path, fps=30)
        return jsonify({"success": True, "message": "Video successfully rendered"})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5050, debug=False)
