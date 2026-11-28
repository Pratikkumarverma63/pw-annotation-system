"""
Layout Planner: Coordinates, Timing & Pedagogical Whiteboard Flow
Maps Whisper audio transcription timestamps to blackboard coordinates
and constructs TimedStrokeGroups for natural educational rendering.
"""

from core.stroke_engine import (
    TimedStrokeGroup,
    build_text_strokes,
    build_radical_expression,
    build_underline_stroke,
    build_bounding_box_strokes,
    build_highlight_ellipse_strokes,
    catmull_rom_spline,
    add_biomechanical_jitter,
    StrokePath
)

def build_checkmark_strokes(x, y, size=40, color=(10, 140, 40), base_width=5.5):
    """Draws an energetic teacher checkmark."""
    pts = [
        (x, y + size * 0.4),
        (x + size * 0.35, y + size * 0.85),
        (x + size * 1.1, y - size * 0.2)
    ]
    smooth = catmull_rom_spline(pts, num_points_per_seg=15)
    smooth = add_biomechanical_jitter(smooth, amplitude=0.8)
    return [StrokePath(smooth, color=color, base_width=base_width)]


def get_distance_problem_timeline():
    """
    Returns the complete list of TimedStrokeGroup objects precisely synchronized
    to input2_narration.mp3.
    """
    timeline = []

    # 1. Underline A(1, 2) in question
    # Audio: 5.40s - 6.96s ("points A 1, 2")
    und1 = build_underline_stroke(1275, 235, 1530, 235, color=(220, 35, 35), base_width=5.0)
    timeline.append(TimedStrokeGroup("underline_pt_A", 5.4, 6.8, und1))

    # Coordinate label (x1, y1)
    lbl1, _, _ = build_text_strokes("(x_1, y_1)", 1325, 260, font_size=40, color=(200, 35, 35), base_width=4.0)
    timeline.append(TimedStrokeGroup("label_pt_A", 6.8, 7.8, lbl1))

    # 2. Underline (4, 6) in question
    # Audio: 7.34s - 8.32s ("and 4, 6")
    und2 = build_underline_stroke(1675, 235, 1845, 235, color=(220, 35, 35), base_width=5.0)
    timeline.append(TimedStrokeGroup("underline_pt_B", 7.8, 8.8, und2))

    # Coordinate label (x2, y2)
    lbl2, _, _ = build_text_strokes("(x_2, y_2)", 1690, 260, font_size=40, color=(200, 35, 35), base_width=4.0)
    timeline.append(TimedStrokeGroup("label_pt_B", 8.8, 9.8, lbl2))

    # 3. Distance Formula Header
    # Audio: 13.1s - 15.5s ("We know that distance between 2 points...")
    hdr_strokes, _, _ = build_text_strokes("Distance Formula:", 1420, 340, font_size=52, color=(25, 60, 190), base_width=5.0)
    timeline.append(TimedStrokeGroup("header_formula", 13.5, 15.5, hdr_strokes))

    # 4. Formula: d = sqrt((x2 - x1)^2 + (y2 - y1)^2)
    # Audio: 15.7s - 24.1s ("...is given as under root of x2 minus x1 whole square plus y2 minus y1 whole square")
    d_eq, end_d, _ = build_text_strokes("d = ", 1420, 440, font_size=65, color=(25, 25, 25), base_width=5.2)
    rad_formula, _, _ = build_radical_expression("(x_2 - x_1)^2 + (y_2 - y_1)^2", end_d, 440, font_size=65, color=(25, 25, 25), base_width=5.2)
    timeline.append(TimedStrokeGroup("distance_formula", 15.7, 24.2, d_eq + rad_formula))

    # 5. Side note on 3D coordinates
    # Audio: 24.5s - 29.5s ("If there is z coordinate, we will also write plus z2 minus z1 whole square")
    z_note, _, _ = build_text_strokes("[+ (z_2 - z_1)^2 for 3D]", 1620, 545, font_size=44, color=(140, 40, 40), base_width=4.0)
    timeline.append(TimedStrokeGroup("note_3d", 25.0, 29.8, z_note))

    # 6. Substitution Step
    # Audio: 31.0s - 44.6s ("So, doing this calculation, we will get x2 as 4 and we will write as 4 minus 1 whole square plus y2 is 6... write as 6 minus 2 whole square")
    d_sub, end_sub, _ = build_text_strokes("d = ", 1420, 670, font_size=65, color=(25, 25, 25), base_width=5.2)
    rad_sub, _, _ = build_radical_expression("(4 - 1)^2 + (6 - 2)^2", end_sub, 670, font_size=65, color=(25, 25, 25), base_width=5.2)
    timeline.append(TimedStrokeGroup("substitution_step", 31.5, 44.5, d_sub + rad_sub))

    # 7. Simplification Step 1: = sqrt(3^2 + 4^2)
    # Audio: 45.0s - 51.3s ("So, d comes out to be under root of 3 square plus 4 square")
    eq1, end_eq1, _ = build_text_strokes("= ", 1520, 795, font_size=65, color=(25, 25, 25), base_width=5.2)
    rad_step1, _, _ = build_radical_expression("3^2 + 4^2", end_eq1, 795, font_size=65, color=(25, 25, 25), base_width=5.2)
    timeline.append(TimedStrokeGroup("simplify_step1", 45.2, 51.5, eq1 + rad_step1))

    # 8. Simplification Step 2: = sqrt(9 + 16) = sqrt(25)
    # Audio: 52.3s - 59.3s ("which will be equal to under root of 9 plus 16 which comes out to be under root 25")
    eq2, end_eq2, _ = build_text_strokes("= ", 1520, 920, font_size=65, color=(25, 25, 25), base_width=5.2)
    rad_step2, end_r2, _ = build_radical_expression("9 + 16", end_eq2, 920, font_size=65, color=(25, 25, 25), base_width=5.2)
    eq3, end_eq3, _ = build_text_strokes(" = ", end_r2, 920, font_size=65, color=(25, 25, 25), base_width=5.2)
    rad_step3, _, _ = build_radical_expression("25", end_eq3, 920, font_size=65, color=(25, 25, 25), base_width=5.2)
    timeline.append(TimedStrokeGroup("simplify_step2", 52.5, 59.5, eq2 + rad_step2 + eq3 + rad_step3))

    # 9. Final Answer: d = 5 units & Answer Box
    # Audio: 60.1s - 64.1s ("So, the answer will be d is equal to 5 units")
    ans_text, ans_end, _ = build_text_strokes("d = 5 units", 1520, 1070, font_size=75, color=(15, 125, 45), base_width=6.0)
    ans_box = build_bounding_box_strokes(1490, 1010, 560, 140, color=(15, 125, 45), base_width=5.0)
    timeline.append(TimedStrokeGroup("final_answer_text", 60.2, 62.8, ans_text))
    timeline.append(TimedStrokeGroup("final_answer_box", 62.8, 64.2, ans_box))

    # 10. Circling Option (C) 5 units & Checkmark
    # Audio: 64.7s - 68.2s ("So, option number c will be the answer")
    opt_circle = build_highlight_ellipse_strokes(235, 565, 175, 55, color=(15, 140, 45), base_width=5.2)
    chk = build_checkmark_strokes(430, 565, size=45, color=(15, 140, 45), base_width=5.5)
    timeline.append(TimedStrokeGroup("highlight_option_c", 65.0, 67.5, opt_circle))
    timeline.append(TimedStrokeGroup("checkmark_option_c", 67.5, 68.5, chk))

    return timeline
