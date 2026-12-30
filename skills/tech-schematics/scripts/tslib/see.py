"""Shows a schematic as text, so that an agent that cannot open an image can still look at its drawing."""

import math

from . import svgdoc
from .svgdoc import short

FILL = {"ts-main": ":", "ts-tool": ".", "ts-hatch": "x"}


class Canvas:
    def __init__(self, width, height, sx, sy):
        self.sx, self.sy = sx, sy
        self.cols = max(1, math.ceil(width / sx))
        self.rows = max(1, math.ceil(height / sy))
        self.cells = [[" "] * self.cols for _ in range(self.rows)]
        self.is_text = [[False] * self.cols for _ in range(self.rows)]

    def put(self, col, row, char, text=False):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            if text and self.is_text[row][col] and self.cells[row][col] != " " and char != " ":
                char = "?"                      # two texts at the same place
            self.cells[row][col] = char
            self.is_text[row][col] = self.is_text[row][col] or text

    def get(self, col, row):
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.cells[row][col]
        return " "

    def cell(self, x, y):
        return int(x // self.sx), int(y // self.sy)

    def segment(self, a, b, dashed=False):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy)
        across, down = abs(dx) / self.sx, abs(dy) / self.sy
        if across >= 2 * down:
            char = "~" if dashed else "-"
        elif down >= 2 * across:
            char = "!" if dashed else "|"
        else:
            char = "\\" if dx * dy > 0 else "/"
        steps = max(1, int(length / 2))
        for step in range(steps + 1):
            t = step / steps
            col, row = self.cell(a[0] + t * dx, a[1] + t * dy)
            old = self.get(col, row)
            if old in "-~" and char in "|!" or old in "|!" and char in "-~" or old == "+":
                self.put(col, row, "+")
            else:
                self.put(col, row, char)


def picture(drawing, zoom=1):
    """The lines of the text picture."""
    sx, sy = 8 / zoom, 16 / zoom
    canvas = Canvas(drawing.width, drawing.height, sx, sy)
    shapes = [s for s in drawing.shapes if "ts-paper" not in s.classes]

    # Tints first, then lines, then texts: as in the drawing
    for shape in shapes:
        char = next((FILL[c] for c in FILL if c in shape.classes), None)
        if char and shape.is_box:
            x0, y0, x1, y1 = shape.bbox
            for row in range(int(y0 // sy), int(y1 // sy) + 1):
                for col in range(int(x0 // sx), int(x1 // sx) + 1):
                    if svgdoc.contains(shape, ((col + 0.5) * sx, (row + 0.5) * sy)):
                        canvas.put(col, row, char)
    for shape in shapes:
        if "ts-light" in shape.classes and not _is_key_line(drawing, shape):
            continue
        x0, y0, x1, y1 = shape.bbox
        if shape.circle and max(x1 - x0, y1 - y0) < 2.2 * sy:
            col, row = canvas.cell(shape.circle[0], shape.circle[1])
            canvas.put(col, row, "*" if "ts-dot" in shape.classes else "o")
            continue
        if "ts-dot" in shape.classes and max(x1 - x0, y1 - y0) < 1.5 * sy:
            col, row = canvas.cell((x0 + x1) / 2, (y0 + y1) / 2)
            canvas.put(col, row, "*")
            continue
        dashed = bool(shape.classes & {"ts-ref", "ts-guide"})
        for a, b, _ in shape.segments():
            canvas.segment(a, b, dashed)
        if shape.node.tag == "rect":
            for point in shape.outlines[0][0][:4]:
                col, row = canvas.cell(min(point[0], drawing.width - 0.01), min(point[1], drawing.height - 0.01))
                canvas.put(col, row, "+")
    for shape in shapes:
        ends = []
        if shape.has_arrow or "ts-dim" in shape.classes:
            for points, closed, _ in shape.outlines:
                if not closed and len(points) > 1:
                    ends.append((points[-1], points[-2]))
                    if "ts-dim" in shape.classes or "marker-start" in shape.node.attrs:
                        ends.append((points[0], points[1]))
        for tip, before in ends:
            dx, dy = tip[0] - before[0], tip[1] - before[1]
            char = (">" if dx > 0 else "<") if abs(dx) >= abs(dy) else ("v" if dy > 0 else "^")
            back = 0.5 * (sx if abs(dx) >= abs(dy) else sy)
            length = math.hypot(dx, dy) or 1
            col, row = canvas.cell(tip[0] - dx / length * back, tip[1] - dy / length * back)
            canvas.put(col, row, char)
    for text in drawing.texts:
        col = int(round(text.bbox[0] / sx))
        row = int((text.y - 0.3 * text.size) // sy)
        string = text.string
        for index, char in enumerate(string):
            canvas.put(col + index, row, char, text=True)

    lines = []
    ruler = [" "] * (canvas.cols + 8)
    for col in range(0, canvas.cols, 10):
        label = "|" + short(col * sx)
        ruler[col:col + len(label)] = label
    lines.append("   x  " + "".join(ruler).rstrip())
    for row in range(canvas.rows):
        lines.append("%4s  %s" % (short(row * sy), "".join(canvas.cells[row]).rstrip()))
    return lines


def _is_key_line(drawing, shape):
    from . import check
    key = check.key_line(drawing)
    return key is not None and key[0] is shape


def _thing_at(drawing, point, arrow):
    """What an end of an arrow touches."""
    best = None
    for shape in drawing.shapes:
        if shape is arrow or "ts-paper" in shape.classes or not (shape.is_box or "ts-dot" in shape.classes):
            continue
        distance = svgdoc.distance_to_outline(shape, point)
        if svgdoc.contains(shape, point) and distance > 2:
            continue
        if distance <= 2.5 and (best is None or distance < best[0]):
            best = (distance, shape)
    if best:
        shape = best[1]
        if "ts-dot" in shape.classes:
            return "a dot at (%s, %s)" % (short(point[0]), short(point[1]))
        label = drawing.label_of(shape)
        return '"%s"' % label if label else "the %s of line %d" % ("circle" if shape.circle else "box", shape.line)
    for shape in drawing.shapes:
        if shape is arrow or not shape.is_line or "ts-light" in shape.classes:
            continue
        if any(svgdoc.distance_to_segment(point, a, b) <= 1.6 for a, b, _ in shape.segments()):
            return "the line of line %d" % shape.line
    near = None
    for text in drawing.texts:
        x0, y0, x1, y1 = text.bbox
        distance = math.hypot(max(x0 - point[0], 0, point[0] - x1), max(y0 - point[1], 0, point[1] - y1))
        if distance <= 30 and (near is None or distance < near[0]):
            near = (distance, text)
    if near:
        return 'nothing, near the text "%s"' % near[1].string
    return "nothing, at (%s, %s)" % (short(point[0]), short(point[1]))


def links(drawing):
    """One line for each arrow: what it starts from and what it ends on."""
    lines = []
    for shape in drawing.shapes:
        if not shape.has_arrow or shape.use is not None:
            continue
        for points, closed, _ in shape.outlines:
            if closed or len(points) < 2:
                continue
            dashed = " (dashed)" if "ts-ref" in shape.classes else ""
            lines.append("line %d: from %s to %s%s" % (shape.line, _thing_at(drawing, points[0], shape),
                                                       _thing_at(drawing, points[-1], shape), dashed))
    return lines


def boxes(drawing):
    """One line for each box that has a text: its words and its place."""
    lines = []
    for shape in drawing.shapes:
        if not shape.is_box or "ts-tag" in shape.classes or shape.use is not None:
            continue
        label = drawing.label_of(shape)
        if not label:
            continue
        x0, y0, x1, y1 = shape.bbox
        tint = "gray" if "ts-main" in shape.classes else "light gray" if "ts-tool" in shape.classes else \
            "hatched" if "ts-hatch" in shape.classes else "white"
        lines.append('line %d: "%s", %s, x=%s to %s, y=%s to %s' % (shape.line, label, tint, short(x0), short(x1), short(y0), short(y1)))
    return lines


def report(drawing, zoom=1):
    out = ["PICTURE of %s by %s. One letter is %s wide and %s high. Numbers on the left are y, on the top x."
           % (short(drawing.width), short(drawing.height), short(8 / zoom), short(16 / zoom)),
           "  + - |  box or line     ~ !  dashed line     > < ^ v  arrow head     * dot     o small circle",
           "  : gray     . light gray     x hatched     ? two texts at the same place", ""]
    out += picture(drawing, zoom)
    found = boxes(drawing)
    if found:
        out += ["", "BOXES"] + ["  " + line for line in found]
    found = links(drawing)
    if found:
        out += ["", "ARROWS: check that each one goes from the right thing to the right thing"] + ["  " + line for line in found]
    out += ["", "This picture is rough: small texts look wider than they are. For sizes, trust: ts.py check FILE"]
    return out
