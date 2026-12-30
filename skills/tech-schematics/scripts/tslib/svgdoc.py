"""Reads a schematic: every element with its line in the file, and the place of every shape and text."""

import math
import re
import xml.parsers.expat

from . import metrics

LINE_CLASSES = {"ts-wire", "ts-flow", "ts-thin", "ts-ref", "ts-guide", "ts-dim", "ts-light"}
BOX_CLASSES = {"ts-part", "ts-main", "ts-tool", "ts-hatch", "ts-tag"}
FILL_CLASSES = BOX_CLASSES | {"ts-dot", "ts-paper"}


class Node:
    """One element of the file."""

    def __init__(self, tag, attrs, line, start, parent):
        self.tag = tag
        self.attrs = attrs
        self.line = line
        self.start = start      # byte where the element starts
        self.tag_end = None     # byte after its start tag
        self.end = None         # byte after the element
        self.parent = parent
        self.children = []
        self.content = []       # texts and child nodes, in order

    @property
    def classes(self):
        return self.attrs.get("class", "").split()

    def iter(self):
        yield self
        for child in self.children:
            yield from child.iter()

    def find(self, tag):
        for node in self.iter():
            if node.tag == tag:
                return node
        return None

    def inside(self, tag):
        node = self.parent
        while node is not None:
            if node.tag == tag:
                return True
            node = node.parent
        return False

    def text(self):
        """The text of the element and of its children, with single spaces."""
        parts = []
        for part in self.content:
            parts.append(part if isinstance(part, str) else part.text())
        return re.sub(r"\s+", " ", "".join(parts)).strip()


class ParseError(Exception):
    def __init__(self, message, line, column):
        Exception.__init__(self, message)
        self.line = line
        self.column = column


def _end_of_tag(source, start):
    """The byte after the '>' that closes the tag that starts at 'start'."""
    quote = None
    for index in range(start, len(source)):
        char = source[index:index + 1]
        if quote:
            if char == quote:
                quote = None
        elif char in (b'"', b"'"):
            quote = char
        elif char == b">":
            return index + 1
    return len(source)


def parse(source):
    """Parse the bytes of an SVG file. Returns (root, comments). A comment is (line, text, start, end)."""
    if isinstance(source, str):
        source = source.encode("utf-8")
    parser = xml.parsers.expat.ParserCreate()
    stack = []
    roots = []
    comments = []

    def start(tag, attrs):
        tag = tag.split(":")[-1]
        if "xlink:href" in attrs and "href" not in attrs:
            attrs["href"] = attrs["xlink:href"]
        parent = stack[-1] if stack else None
        node = Node(tag, attrs, parser.CurrentLineNumber, parser.CurrentByteIndex, parent)
        node.tag_end = _end_of_tag(source, node.start)
        if parent is not None:
            parent.children.append(node)
            parent.content.append(node)
        else:
            roots.append(node)
        stack.append(node)

    def end(tag):
        node = stack.pop()
        index = parser.CurrentByteIndex
        node.end = _end_of_tag(source, index)

    def chars(data):
        if stack:
            stack[-1].content.append(data)

    def comment(data):
        index = parser.CurrentByteIndex
        comments.append((parser.CurrentLineNumber, data, index, source.find(b"-->", index) + 3))

    parser.StartElementHandler = start
    parser.EndElementHandler = end
    parser.CharacterDataHandler = chars
    parser.CommentHandler = comment
    try:
        parser.Parse(source, True)
    except xml.parsers.expat.ExpatError as error:
        raise ParseError(xml.parsers.expat.errors.messages[error.code], error.lineno, error.offset + 1)
    return roots[0], comments


# ---------------------------------------------------------------------------------------------------------------
# Geometry

IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def multiply(m, n):
    """The transform n, then m."""
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f)


def apply(m, point):
    x, y = point
    return (m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5])


def numbers(text):
    return [float(n) for n in re.findall(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?", text or "")]


def number(text, default=0.0):
    found = numbers(text)
    return found[0] if found else default


def parse_transform(text):
    matrix = IDENTITY
    for name, args in re.findall(r"(\w+)\s*\(([^)]*)\)", text or ""):
        v = numbers(args)
        if name == "translate" and v:
            step = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale" and v:
            step = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate" and v:
            angle = math.radians(v[0])
            cos, sin = math.cos(angle), math.sin(angle)
            step = (cos, sin, -sin, cos, 0, 0)
            if len(v) >= 3:
                step = multiply(multiply((1, 0, 0, 1, v[1], v[2]), step), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == "matrix" and len(v) == 6:
            step = tuple(v)
        else:
            continue
        matrix = multiply(matrix, step)
    return matrix


PATH_TOKEN = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")
ARGUMENTS = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}


def path_commands(d):
    """The commands of a path: (letter, [numbers])."""
    tokens = PATH_TOKEN.findall(d or "")
    commands = []
    index = 0
    letter = None
    while index < len(tokens):
        token = tokens[index]
        if token.isalpha():
            letter = token
            index += 1
            if letter in "Zz":
                commands.append((letter, []))
                continue
        elif letter is None:
            break
        count = ARGUMENTS[letter.upper()]
        if count == 0:
            index += 1
            continue
        args = tokens[index:index + count]
        if len(args) < count or any(a.isalpha() for a in args):
            break
        commands.append((letter, [float(a) for a in args]))
        index += count
        if letter == "M":
            letter = "L"
        elif letter == "m":
            letter = "l"
    return commands


def _arc(p0, rx, ry, rotation, large, sweep, p1):
    """Points of an elliptical arc, from p0 (not included) to p1 (included)."""
    if rx == 0 or ry == 0 or p0 == p1:
        return [p1]
    rx, ry = abs(rx), abs(ry)
    phi = math.radians(rotation)
    cos, sin = math.cos(phi), math.sin(phi)
    dx, dy = (p0[0] - p1[0]) / 2, (p0[1] - p1[1]) / 2
    x1, y1 = cos * dx + sin * dy, -sin * dx + cos * dy
    scale = (x1 / rx) ** 2 + (y1 / ry) ** 2
    if scale > 1:
        rx, ry = rx * math.sqrt(scale), ry * math.sqrt(scale)
    top = max(0.0, (rx * ry) ** 2 - (rx * y1) ** 2 - (ry * x1) ** 2)
    bottom = (rx * y1) ** 2 + (ry * x1) ** 2
    factor = math.sqrt(top / bottom) if bottom else 0.0
    if bool(large) == bool(sweep):
        factor = -factor
    cx1, cy1 = factor * rx * y1 / ry, -factor * ry * x1 / rx
    cx = cos * cx1 - sin * cy1 + (p0[0] + p1[0]) / 2
    cy = sin * cx1 + cos * cy1 + (p0[1] + p1[1]) / 2
    start = math.atan2((y1 - cy1) / ry, (x1 - cx1) / rx)
    stop = math.atan2((-y1 - cy1) / ry, (-x1 - cx1) / rx)
    delta = stop - start
    if sweep and delta < 0:
        delta += 2 * math.pi
    elif not sweep and delta > 0:
        delta -= 2 * math.pi
    steps = max(2, int(abs(delta) / math.radians(8)) + 1)
    points = []
    for step in range(1, steps + 1):
        angle = start + delta * step / steps
        px, py = rx * math.cos(angle), ry * math.sin(angle)
        points.append((cos * px - sin * py + cx, sin * px + cos * py + cy))
    points[-1] = p1
    return points


def flatten(d):
    """A path as subpaths. A subpath is (points, closed, straight): 'straight' has one flag for each segment,
    true when the segment is a straight line of the file and not a piece of a curve."""
    subpaths = []
    points, straight = [], []
    current = (0.0, 0.0)
    start = (0.0, 0.0)
    control = None
    previous = ""

    def close(closed):
        if len(points) > 1:
            subpaths.append((list(points), closed, list(straight)))

    for letter, a in path_commands(d):
        upper = letter.upper()
        relative = letter.islower()
        ox, oy = current if relative else (0.0, 0.0)
        if upper == "M":
            close(False)
            current = (a[0] + ox, a[1] + oy)
            start = current
            points, straight = [current], []
        elif upper in "LHV":
            if upper == "L":
                target = (a[0] + ox, a[1] + oy)
            elif upper == "H":
                target = (a[0] + ox, current[1])
            else:
                target = (current[0], a[0] + oy)
            points.append(target)
            straight.append(True)
            current = target
        elif upper in "CSQT":
            if upper == "C":
                c1, c2, target = (a[0] + ox, a[1] + oy), (a[2] + ox, a[3] + oy), (a[4] + ox, a[5] + oy)
            elif upper == "S":
                c1 = (2 * current[0] - control[0], 2 * current[1] - control[1]) if previous in "CS" and control else current
                c2, target = (a[0] + ox, a[1] + oy), (a[2] + ox, a[3] + oy)
            elif upper == "Q":
                q, target = (a[0] + ox, a[1] + oy), (a[2] + ox, a[3] + oy)
            else:
                q = (2 * current[0] - control[0], 2 * current[1] - control[1]) if previous in "QT" and control else current
                target = (a[0] + ox, a[1] + oy)
            if upper in "QT":
                c1 = (current[0] + 2 / 3 * (q[0] - current[0]), current[1] + 2 / 3 * (q[1] - current[1]))
                c2 = (target[0] + 2 / 3 * (q[0] - target[0]), target[1] + 2 / 3 * (q[1] - target[1]))
                control = q
            else:
                control = c2
            for step in range(1, 13):
                t = step / 12
                u = 1 - t
                points.append((u ** 3 * current[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t ** 3 * target[0],
                               u ** 3 * current[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t ** 3 * target[1]))
                straight.append(False)
            current = target
        elif upper == "A":
            target = (a[5] + ox, a[6] + oy)
            for point in _arc(current, a[0], a[1], a[2], a[3], a[4], target):
                points.append(point)
                straight.append(False)
            current = target
        elif upper == "Z":
            if points and points[-1] != start:
                points.append(start)
                straight.append(True)
            close(True)
            current = start
            points, straight = [current], []
        previous = upper
    close(False)
    return subpaths


class Item:
    """One thing that is drawn: a shape or a text, at its real place."""

    def __init__(self, kind, node, classes, use=None):
        self.kind = kind            # 'shape' or 'text'
        self.node = node
        self.classes = set(classes)
        self.use = use              # the <use> element that draws it, if any
        self.line = (use or node).line
        self.outlines = []          # for a shape: (points, closed, straight)
        self.circle = None          # (cx, cy, rx, ry) when the shape is a circle or an ellipse
        self.string = ""
        self.bbox = None

    @property
    def is_line(self):
        return bool(self.classes & LINE_CLASSES) and not self.classes & FILL_CLASSES

    @property
    def is_box(self):
        return bool(self.classes & BOX_CLASSES) and any(closed for _, closed, _ in self.outlines)

    @property
    def has_arrow(self):
        return "ts-flow" in self.classes or "marker-end" in self.node.attrs

    def segments(self):
        for points, _, straight in self.outlines:
            for index in range(len(points) - 1):
                yield points[index], points[index + 1], straight[index]

    def name(self):
        return "<%s>" % self.node.tag


def _bbox(points):
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    return (min(xs), min(ys), max(xs), max(ys))


def text_runs(node, inherited=()):
    """The pieces of a text with their classes: (string, classes)."""
    classes = tuple(inherited) + tuple(node.classes)
    for part in node.content:
        if isinstance(part, str):
            yield part, classes
        elif part.tag == "tspan":
            yield from text_runs(part, classes)


def measure_text(node):
    """(width, font size, string) of a <text> element."""
    base = 14
    bold = mono = False
    for cls in node.classes:
        if cls in metrics.SIZES:
            base = metrics.SIZES[cls]
        if cls == "ts-name":
            bold = True
        if cls == "ts-code":
            mono = True
    pieces = [[re.sub(r"\s+", " ", string), classes] for string, classes in text_runs(node)]
    # White space at both ends of a text is not drawn
    while pieces and not pieces[0][0].strip():
        pieces.pop(0)
    while pieces and not pieces[-1][0].strip():
        pieces.pop()
    if pieces:
        pieces[0][0] = pieces[0][0].lstrip()
        pieces[-1][0] = pieces[-1][0].rstrip()
    total = 0.0
    for string, classes in pieces:
        size = base
        italic = False
        if "ts-var" in classes:
            size *= 1.1
            italic = True
        if "ts-sub" in classes:
            size *= 0.7
            italic = False
        total += metrics.width(string, size, bold=bold and not italic, italic=italic, mono=mono and not italic)
    return total, base, "".join(string for string, _ in pieces)


class Drawing:
    """A schematic that has been read."""

    def __init__(self, source):
        if isinstance(source, str):
            source = source.encode("utf-8")
        self.source = source
        self.root, self.comments = parse(source)
        self.ids = {}
        for node in self.root.iter():
            if "id" in node.attrs:
                self.ids.setdefault(node.attrs["id"], node)
        box = numbers(self.root.attrs.get("viewBox", ""))
        self.width = box[2] if len(box) == 4 else number(self.root.attrs.get("width"), 0)
        self.height = box[3] if len(box) == 4 else number(self.root.attrs.get("height"), 0)
        self.items = []
        self._collect(self.root, IDENTITY, None, ())
        self.shapes = [item for item in self.items if item.kind == "shape"]
        self.texts = [item for item in self.items if item.kind == "text"]

    # -- reading ------------------------------------------------------------------------------------------------

    def _collect(self, node, matrix, use, depth):
        for child in node.children:
            if child.tag in ("defs", "style", "title", "desc", "marker", "pattern"):
                continue
            self._draw(child, matrix, use, depth)

    def _draw(self, node, matrix, use, depth):
        a = node.attrs
        if "transform" in a:
            matrix = multiply(matrix, parse_transform(a["transform"]))
        if node.tag == "g":
            self._collect(node, matrix, use, depth)
        elif node.tag == "use":
            target = self.ids.get(a.get("href", "").lstrip("#"))
            if target is None or target in depth:
                return
            inner = multiply(matrix, (1, 0, 0, 1, number(a.get("x")), number(a.get("y"))))
            self._draw(target, inner, use or node, depth + (target,))
        elif node.tag == "rect":
            x, y, w, h = (number(a.get(k)) for k in ("x", "y", "width", "height"))
            corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
            item = Item("shape", node, node.classes, use)
            item.outlines = [([apply(matrix, p) for p in corners], True, [True] * 4)]
            self._add(item)
        elif node.tag in ("circle", "ellipse"):
            cx, cy = number(a.get("cx")), number(a.get("cy"))
            rx = number(a.get("r")) if node.tag == "circle" else number(a.get("rx"))
            ry = number(a.get("r")) if node.tag == "circle" else number(a.get("ry"))
            ring = [(cx + rx * math.cos(math.radians(t)), cy + ry * math.sin(math.radians(t))) for t in range(0, 361, 10)]
            item = Item("shape", node, node.classes, use)
            item.outlines = [([apply(matrix, p) for p in ring], True, [False] * 36)]
            centre = apply(matrix, (cx, cy))
            edge = apply(matrix, (cx + rx, cy))
            scale = math.hypot(edge[0] - centre[0], edge[1] - centre[1]) / rx if rx else 1
            item.circle = (centre[0], centre[1], rx * scale, ry * scale)
            self._add(item)
        elif node.tag in ("path", "line", "polyline", "polygon"):
            if node.tag == "path":
                subpaths = flatten(a.get("d", ""))
            elif node.tag == "line":
                subpaths = [([(number(a.get("x1")), number(a.get("y1"))), (number(a.get("x2")), number(a.get("y2")))],
                             False, [True])]
            else:
                v = numbers(a.get("points", ""))
                points = list(zip(v[0::2], v[1::2]))
                if node.tag == "polygon" and points:
                    points.append(points[0])
                subpaths = [(points, node.tag == "polygon", [True] * (len(points) - 1))] if len(points) > 1 else []
            if not subpaths:
                return
            item = Item("shape", node, node.classes, use)
            item.outlines = [([apply(matrix, p) for p in points], closed, straight)
                             for points, closed, straight in subpaths]
            self._add(item)
        elif node.tag == "text":
            width, size, string = measure_text(node)
            if not string:
                return
            x, y = apply(matrix, (number(a.get("x")), number(a.get("y"))))
            classes = node.classes
            left = x - width / 2 if "ts-mid" in classes else x - width if "ts-end" in classes else x
            item = Item("text", node, classes, use)
            item.string = string
            item.x, item.y, item.width, item.size = x, y, width, size
            item.bbox = (left, y - 0.74 * size, left + width, y + 0.22 * size)
            # The part of the text that is always ink: from the base line to the top of a small letter
            item.core = (left, y - 0.62 * size, left + width, y - 0.04 * size)
            self.items.append(item)

    def _add(self, item):
        item.bbox = _bbox([p for points, _, _ in item.outlines for p in points])
        self.items.append(item)

    # -- questions ----------------------------------------------------------------------------------------------

    def defs(self):
        return [node for node in self.root.children if node.tag == "defs"]

    def style(self):
        node = self.root.find("style")
        return "".join(p for p in node.content if isinstance(p, str)) if node else None

    def paper(self):
        for node in self.root.children:
            if node.tag in ("title", "desc", "style", "defs"):
                continue
            return node if node.tag == "rect" and "ts-paper" in node.classes else None
        return None

    def drawn_classes(self):
        """The classes of everything that is really drawn."""
        found = set()
        for item in self.items:
            found |= item.classes
        return found

    def label_of(self, shape):
        """The words that are written in a shape: its bold name first."""
        inside = [t for t in self.texts if contains(shape, ((t.bbox[0] + t.bbox[2]) / 2, t.y - 0.3 * t.size))]
        if not inside:
            return ""
        inside.sort(key=lambda t: ("ts-name" not in t.classes, t.y, t.x))
        names = [t.string for t in inside if "ts-name" in t.classes]
        return " ".join(names) if names else inside[0].string


# ---------------------------------------------------------------------------------------------------------------
# Small geometry tools

def area(bbox):
    return max(0.0, bbox[2] - bbox[0]) * max(0.0, bbox[3] - bbox[1])


def overlap(a, b):
    """The size (width, height) of what two boxes share. Negative when they are apart."""
    return (min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1]))


def contains(shape, point):
    """True when the point is inside a closed outline of the shape."""
    x, y = point
    if shape.circle:
        cx, cy, rx, ry = shape.circle
        return rx > 0 and ry > 0 and ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    inside = False
    for points, closed, _ in shape.outlines:
        if not closed:
            continue
        for index in range(len(points) - 1):
            (x1, y1), (x2, y2) = points[index], points[index + 1]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                inside = not inside
    return inside


def span_at(shape, y):
    """The left and right limits of a closed shape on the horizontal line y, or None."""
    if shape.circle:
        cx, cy, rx, ry = shape.circle
        if ry <= 0 or abs(y - cy) >= ry:
            return None
        half = rx * math.sqrt(1 - ((y - cy) / ry) ** 2)
        return (cx - half, cx + half)
    crossings = []
    for points, closed, _ in shape.outlines:
        if not closed:
            continue
        for index in range(len(points) - 1):
            (x1, y1), (x2, y2) = points[index], points[index + 1]
            if (y1 > y) != (y2 > y):
                crossings.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
    return (min(crossings), max(crossings)) if len(crossings) >= 2 else None


def distance_to_segment(point, a, b):
    px, py = point
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    length = dx * dx + dy * dy
    t = 0.0 if length == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / length))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def distance_to_outline(shape, point):
    if shape.circle and abs(shape.circle[2] - shape.circle[3]) < 1e-6:
        cx, cy, r, _ = shape.circle
        return abs(math.hypot(point[0] - cx, point[1] - cy) - r)
    return min((distance_to_segment(point, a, b) for a, b, _ in shape.segments()), default=float("inf"))


def clip_length(a, b, box):
    """The length of the part of the segment a-b that is inside the box."""
    x0, y0, x1, y1 = box
    dx, dy = b[0] - a[0], b[1] - a[1]
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q < 0:
                return 0.0
        else:
            t = q / p
            if p < 0:
                t0 = max(t0, t)
            else:
                t1 = min(t1, t)
    return max(0.0, t1 - t0) * math.hypot(dx, dy)


def short(value):
    """A number as it is written in a file: at most two decimals."""
    text = "%.2f" % value
    text = text.rstrip("0").rstrip(".") if "." in text else text
    return "0" if text == "-0" else text
