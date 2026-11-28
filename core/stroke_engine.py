"""
Stroke Engine: Realistic Mathematical & Handwriting Vector Synthesis
Simulates human handwriting with Catmull-Rom splines, velocity-pressure dynamics,
stroke-order kinematics, and bio-mechanical micro-tremor.
"""

import math
import numpy as np
import cv2

# Comprehensive handwritten glyph library on a 100x100 virtual grid.
RAW_GLYPHS = {
    # Lowercase
    'a': [
        [(65, 55), (48, 42), (32, 55), (35, 75), (52, 85), (65, 75)],
        [(65, 45), (65, 85)]
    ],
    'b': [
        [(35, 15), (35, 85)],
        [(35, 52), (58, 45), (68, 62), (62, 82), (35, 85)]
    ],
    'c': [
        [(68, 45), (48, 40), (32, 58), (35, 75), (55, 85), (70, 78)]
    ],
    'd': [
        [(68, 55), (52, 42), (32, 55), (32, 75), (52, 85), (68, 75)],
        [(68, 15), (68, 85), (74, 88)]
    ],
    'e': [
        [(32, 62), (68, 58), (62, 42), (42, 42), (32, 60), (45, 85), (68, 80)]
    ],
    'f': [
        [(65, 18), (50, 15), (42, 28), (42, 85)],
        [(28, 48), (62, 48)]
    ],
    'g': [
        [(65, 52), (48, 42), (32, 52), (35, 72), (52, 82), (65, 72)],
        [(65, 45), (65, 96), (48, 108), (32, 98)]
    ],
    'h': [
        [(32, 15), (32, 85)],
        [(32, 55), (50, 42), (68, 48), (68, 85)]
    ],
    'i': [
        [(50, 45), (50, 85)],
        [(50, 30), (50, 33)]
    ],
    'j': [
        [(55, 45), (55, 98), (42, 106), (30, 98)],
        [(55, 30), (55, 33)]
    ],
    'k': [
        [(35, 15), (35, 85)],
        [(68, 42), (38, 62), (70, 85)]
    ],
    'l': [
        [(48, 15), (48, 80), (58, 86)]
    ],
    'm': [
        [(22, 45), (22, 85)],
        [(22, 55), (36, 42), (48, 52), (48, 85)],
        [(48, 55), (62, 42), (75, 52), (75, 85)]
    ],
    'n': [
        [(28, 45), (28, 85)],
        [(28, 55), (48, 42), (68, 50), (68, 85)]
    ],
    'o': [
        [(50, 42), (32, 55), (35, 75), (52, 85), (68, 72), (65, 52), (50, 42)]
    ],
    'p': [
        [(32, 45), (32, 105)],
        [(32, 52), (58, 45), (68, 58), (62, 78), (32, 80)]
    ],
    'q': [
        [(65, 52), (48, 42), (32, 55), (35, 75), (52, 85), (65, 75)],
        [(65, 45), (65, 105)]
    ],
    'r': [
        [(35, 45), (35, 85)],
        [(35, 58), (52, 45), (68, 48)]
    ],
    's': [
        [(68, 45), (52, 40), (35, 50), (50, 62), (68, 72), (55, 85), (32, 82)]
    ],
    't': [
        [(48, 22), (48, 80), (62, 86)],
        [(30, 46), (68, 46)]
    ],
    'u': [
        [(28, 45), (28, 75), (48, 86), (68, 75), (68, 45)],
        [(68, 58), (68, 86)]
    ],
    'v': [
        [(25, 45), (50, 85), (75, 45)]
    ],
    'w': [
        [(20, 45), (35, 85), (50, 58), (65, 85), (80, 45)]
    ],
    'x': [
        [(28, 45), (48, 65), (72, 85)],
        [(72, 45), (52, 65), (28, 85)]
    ],
    'y': [
        [(25, 45), (45, 68), (62, 70)],
        [(75, 45), (55, 72), (38, 98), (28, 105)]
    ],
    'z': [
        [(28, 45), (72, 45), (32, 85), (75, 85)]
    ],

    # Uppercase
    'A': [
        [(50, 18), (22, 88)],
        [(50, 18), (78, 88)],
        [(32, 62), (68, 62)]
    ],
    'B': [
        [(30, 18), (30, 88)],
        [(30, 18), (60, 22), (65, 48), (30, 52)],
        [(30, 52), (65, 55), (68, 82), (30, 88)]
    ],
    'C': [
        [(74, 30), (48, 20), (25, 45), (28, 70), (48, 88), (75, 82)]
    ],
    'D': [
        [(28, 18), (28, 88)],
        [(28, 18), (62, 22), (76, 45), (74, 68), (58, 88), (28, 88)]
    ],
    'E': [
        [(32, 18), (32, 88)],
        [(32, 20), (72, 20)],
        [(32, 52), (62, 52)],
        [(32, 86), (75, 86)]
    ],
    'F': [
        [(32, 18), (32, 88)],
        [(32, 20), (72, 20)],
        [(32, 52), (62, 52)]
    ],
    'O': [
        [(50, 18), (25, 42), (25, 68), (50, 88), (75, 68), (75, 42), (50, 18)]
    ],
    'P': [
        [(32, 18), (32, 88)],
        [(32, 18), (65, 22), (72, 45), (62, 58), (32, 58)]
    ],
    'R': [
        [(32, 18), (32, 88)],
        [(32, 18), (65, 22), (72, 45), (62, 58), (32, 58)],
        [(52, 58), (75, 88)]
    ],
    'S': [
        [(72, 32), (50, 20), (32, 35), (48, 52), (72, 68), (55, 88), (28, 82)]
    ],
    'T': [
        [(20, 20), (80, 20)],
        [(50, 20), (50, 88)]
    ],

    # Digits
    '0': [
        [(50, 20), (26, 45), (26, 70), (50, 90), (74, 70), (74, 45), (50, 20)]
    ],
    '1': [
        [(35, 35), (50, 20), (50, 88)],
        [(32, 88), (68, 88)]
    ],
    '2': [
        [(28, 38), (42, 22), (68, 26), (72, 45), (30, 88), (78, 88)]
    ],
    '3': [
        [(28, 28), (68, 26), (48, 48), (70, 62), (65, 82), (45, 90), (28, 82)]
    ],
    '4': [
        [(62, 20), (25, 65), (78, 65)],
        [(62, 20), (62, 88)]
    ],
    '5': [
        [(68, 22), (32, 22), (30, 50), (65, 52), (72, 70), (60, 88), (32, 85)]
    ],
    '6': [
        [(65, 25), (38, 45), (28, 68), (42, 90), (68, 82), (70, 62), (52, 54), (32, 62)]
    ],
    '7': [
        [(25, 22), (78, 22), (45, 88)]
    ],
    '8': [
        [(50, 22), (32, 35), (50, 52), (68, 70), (50, 88), (32, 70), (50, 52), (68, 35), (50, 22)]
    ],
    '9': [
        [(68, 55), (48, 54), (30, 40), (45, 22), (68, 30), (70, 65), (58, 88), (38, 88)]
    ],

    # Math Symbols
    '=': [
        [(18, 44), (82, 44)],
        [(18, 64), (82, 64)]
    ],
    '+': [
        [(18, 52), (82, 52)],
        [(50, 22), (50, 82)]
    ],
    '-': [
        [(20, 52), (80, 52)]
    ],
    '(': [
        [(68, 12), (38, 48), (68, 92)]
    ],
    ')': [
        [(32, 12), (62, 48), (32, 92)]
    ],
    '[': [
        [(65, 15), (32, 15), (32, 88), (65, 88)]
    ],
    ']': [
        [(35, 15), (68, 15), (68, 88), (35, 88)]
    ],
    ',': [
        [(50, 78), (52, 84), (42, 96)]
    ],
    '.': [
        [(48, 82), (52, 82), (52, 86), (48, 86)]
    ],
    ':': [
        [(50, 40), (50, 44)],
        [(50, 75), (50, 79)]
    ],
    ' ': []
}

def catmull_rom_spline(pts, num_points_per_seg=15):
    """Generates a smooth Catmull-Rom spline through control points."""
    if len(pts) < 2:
        return pts
    if len(pts) == 2:
        t = np.linspace(0, 1, num_points_per_seg)
        return [(pts[0][0]*(1-ti) + pts[1][0]*ti, pts[0][1]*(1-ti) + pts[1][1]*ti) for ti in t]

    padded = [pts[0]] + list(pts) + [pts[-1]]
    result = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = padded[i], padded[i+1], padded[i+2], padded[i+3]
        for t in np.linspace(0, 1, num_points_per_seg, endpoint=(i == len(pts)-2)):
            t2 = t * t
            t3 = t2 * t
            q0 = -t3 + 2*t2 - t
            q1 = 3*t3 - 5*t2 + 2
            q2 = -3*t3 + 4*t2 + t
            q3 = t3 - t2
            x = 0.5 * (p0[0]*q0 + p1[0]*q1 + p2[0]*q2 + p3[0]*q3)
            y = 0.5 * (p0[1]*q0 + p1[1]*q1 + p2[1]*q2 + p3[1]*q3)
            result.append((x, y))
    return result

def add_biomechanical_jitter(points, amplitude=0.8, freq=0.25):
    """Adds subtle biological hand tremor so lines look truly hand-drawn."""
    if len(points) < 3:
        return points
    jittered = []
    n = len(points)
    for idx, (x, y) in enumerate(points):
        env = math.sin(math.pi * idx / max(1, n - 1))
        jx = amplitude * env * math.sin(idx * freq + 0.3)
        jy = amplitude * env * math.cos(idx * freq * 1.3 + 0.7)
        jittered.append((x + jx, y + jy))
    return jittered

class StrokePath:
    """A single continuous stroke with timestamps, lengths, and point coordinates."""
    def __init__(self, points, color=(20, 20, 20), base_width=4.0):
        self.points = points
        self.color = color
        self.base_width = base_width
        self.lengths = self._compute_cumulative_lengths()
        self.total_length = self.lengths[-1] if self.lengths else 0.0

    def _compute_cumulative_lengths(self):
        if not self.points:
            return []
        lengths = [0.0]
        cur = 0.0
        for i in range(1, len(self.points)):
            dx = self.points[i][0] - self.points[i-1][0]
            dy = self.points[i][1] - self.points[i-1][1]
            cur += math.hypot(dx, dy)
            lengths.append(cur)
        return lengths

    def get_partial_points(self, progress):
        """Returns points up to progress in [0, 1], and the tip point."""
        if not self.points or progress <= 0:
            return [], None
        if progress >= 1.0:
            return self.points, self.points[-1]

        target_len = progress * self.total_length
        idx = np.searchsorted(self.lengths, target_len)
        if idx == 0:
            return [self.points[0]], self.points[0]
        if idx >= len(self.points):
            return self.points, self.points[-1]

        l_prev = self.lengths[idx-1]
        l_next = self.lengths[idx]
        seg_len = max(1e-5, l_next - l_prev)
        alpha = (target_len - l_prev) / seg_len

        p0 = self.points[idx-1]
        p1 = self.points[idx]
        interp_x = p0[0] + alpha * (p1[0] - p0[0])
        interp_y = p0[1] + alpha * (p1[1] - p0[1])

        partial = self.points[:idx] + [(interp_x, interp_y)]
        return partial, (interp_x, interp_y)


class TimedStrokeGroup:
    """A logical unit of writing (e.g. formula, underline, box) with start/end time."""
    def __init__(self, name, start_time, end_time, strokes):
        self.name = name
        self.start_time = start_time
        self.end_time = end_time
        self.strokes = strokes
        self.total_length = sum(s.total_length for s in strokes)

    def get_active_strokes(self, current_time):
        """
        Returns list of (points, color, width) to draw at current_time,
        and pen_tip (x, y) if currently writing, else None.
        """
        if current_time < self.start_time:
            return [], None

        if current_time >= self.end_time:
            res = []
            for s in self.strokes:
                res.append((s.points, s.color, s.base_width))
            return res, None

        dt = (current_time - self.start_time) / max(0.01, self.end_time - self.start_time)
        # Minimum-jerk acceleration profile
        t_jerk = 10 * (dt**3) - 15 * (dt**4) + 6 * (dt**5)
        target_len = t_jerk * self.total_length

        res = []
        cur_accum = 0.0
        active_tip = None

        for s in self.strokes:
            s_len = s.total_length
            if cur_accum + s_len <= target_len:
                res.append((s.points, s.color, s.base_width))
                active_tip = s.points[-1] if s.points else active_tip
            elif cur_accum < target_len:
                rem = target_len - cur_accum
                prog = rem / max(1e-5, s_len)
                pts, tip = s.get_partial_points(prog)
                if pts:
                    res.append((pts, s.color, s.base_width))
                active_tip = tip
            cur_accum += s_len

        return res, active_tip


def build_text_strokes(text, origin_x, origin_y, font_size=50, color=(30, 30, 30), base_width=4.5):
    """
    Constructs handwritten strokes for a text string at (origin_x, origin_y).
    Supports subscripts via '_' and superscripts via '^'.
    """
    strokes = []
    cursor_x = origin_x
    cursor_y = origin_y

    i = 0
    while i < len(text):
        char = text[i]
        scale = font_size / 100.0
        y_offset = 0

        if char == '_' and i + 1 < len(text):
            i += 1
            char = text[i]
            scale *= 0.65
            y_offset = font_size * 0.35
        elif char == '^' and i + 1 < len(text):
            i += 1
            char = text[i]
            scale *= 0.65
            y_offset = -font_size * 0.40

        if char == ' ':
            cursor_x += font_size * 0.35
            i += 1
            continue

        raw = RAW_GLYPHS.get(char, RAW_GLYPHS.get(char.lower(), []))
        for raw_stroke in raw:
            pts = []
            for rx, ry in raw_stroke:
                px = cursor_x + rx * scale
                py = cursor_y + y_offset + ry * scale
                pts.append((px, py))
            smooth_pts = catmull_rom_spline(pts, num_points_per_seg=12)
            jittered_pts = add_biomechanical_jitter(smooth_pts, amplitude=0.7)
            strokes.append(StrokePath(jittered_pts, color=color, base_width=base_width * (scale / (font_size / 100.0))))

        char_width = font_size * 0.55 if char not in '1i.,:[]' else font_size * 0.35
        cursor_x += char_width * (scale / (font_size / 100.0))
        i += 1

    return strokes, cursor_x, cursor_y


def build_radical_expression(inner_text, origin_x, origin_y, font_size=55, color=(30, 30, 30), base_width=4.5):
    """
    Builds a complete radical/square-root expression:
    1. Hook tick going down-right, sharp down, up to overbar
    2. Inner expression strokes
    3. Overbar extending across the expression length
    """
    hook_width = font_size * 0.45
    hook_height = font_size * 1.15
    inner_start_x = origin_x + hook_width + 10

    inner_strokes, end_x, _ = build_text_strokes(inner_text, inner_start_x, origin_y, font_size, color, base_width)
    total_inner_width = end_x - inner_start_x + 15

    p_entry = (origin_x + 5, origin_y + hook_height * 0.45)
    p_dip = (origin_x + hook_width * 0.35, origin_y + hook_height * 0.55)
    p_bot = (origin_x + hook_width * 0.65, origin_y + hook_height * 0.95)
    p_top = (origin_x + hook_width, origin_y - font_size * 0.30)

    hook_pts = catmull_rom_spline([p_entry, p_dip, p_bot, p_top], num_points_per_seg=15)
    hook_pts = add_biomechanical_jitter(hook_pts, amplitude=0.8)
    hook_stroke = StrokePath(hook_pts, color=color, base_width=base_width * 1.1)

    bar_start = p_top
    bar_end = (inner_start_x + total_inner_width, p_top[1])
    bar_pts = [bar_start, (bar_start[0]*0.5 + bar_end[0]*0.5, bar_start[1] + 1), bar_end]
    bar_smooth = catmull_rom_spline(bar_pts, num_points_per_seg=25)
    bar_smooth = add_biomechanical_jitter(bar_smooth, amplitude=0.6)
    bar_stroke = StrokePath(bar_smooth, color=color, base_width=base_width)

    all_strokes = [hook_stroke] + inner_strokes + [bar_stroke]
    return all_strokes, bar_end[0] + 20, origin_y


def build_underline_stroke(x1, y1, x2, y2, color=(220, 45, 45), base_width=5.0):
    """Creates a natural human underline stroke with organic wave/curvature."""
    ctrl_pts = [
        (x1, y1),
        (x1*0.7 + x2*0.3, y1 + 3),
        (x1*0.3 + x2*0.7, y1 - 2),
        (x2, y2)
    ]
    smooth = catmull_rom_spline(ctrl_pts, num_points_per_seg=25)
    smooth = add_biomechanical_jitter(smooth, amplitude=0.9)
    return [StrokePath(smooth, color=color, base_width=base_width)]


def build_bounding_box_strokes(x, y, w, h, color=(20, 140, 40), base_width=4.5):
    """
    Creates a teacher-style handwritten rectangular box around an answer,
    with 4 overlapping strokes and slight corner overshoots.
    """
    overshoot = 8
    top = catmull_rom_spline([(x - overshoot, y), (x + w*0.5, y - 2), (x + w + overshoot, y)], 15)
    right = catmull_rom_spline([(x + w, y - overshoot), (x + w + 2, y + h*0.5), (x + w, y + h + overshoot)], 15)
    bottom = catmull_rom_spline([(x + w + overshoot, y + h), (x + w*0.5, y + h + 2), (x - overshoot, y + h)], 15)
    left = catmull_rom_spline([(x, y + h + overshoot), (x - 2, y + h*0.5), (x, y - overshoot)], 15)

    all_edges = [top, right, bottom, left]
    strokes = []
    for edge in all_edges:
        edge_jit = add_biomechanical_jitter(edge, amplitude=0.8)
        strokes.append(StrokePath(edge_jit, color=color, base_width=base_width))
    return strokes


def build_highlight_ellipse_strokes(cx, cy, rx, ry, color=(20, 160, 60), base_width=5.0):
    """Creates a natural elliptical circling stroke around an MCQ option."""
    angles = np.linspace(0, 2 * math.pi + 0.35, 36)
    ctrl_pts = []
    for a in angles:
        px = cx + rx * math.cos(a)
        py = cy + ry * math.sin(a)
        ctrl_pts.append((px, py))
    smooth = catmull_rom_spline(ctrl_pts, num_points_per_seg=5)
    smooth = add_biomechanical_jitter(smooth, amplitude=1.2)
    return [StrokePath(smooth, color=color, base_width=base_width)]
