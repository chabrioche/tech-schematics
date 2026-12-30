"""Finds the faults of a schematic that a reader would see, and says how to repair each one."""

import math
import re

from . import skill, svgdoc
from .svgdoc import short

LOOK_ATTRIBUTES = {"style", "fill", "stroke", "stroke-width", "font-family", "font-size", "font-weight", "color",
                   "opacity", "fill-opacity", "stroke-opacity", "stroke-dasharray"}
FORBIDDEN_TAGS = {"script", "image", "foreignObject", "iframe", "link", "animate", "animateTransform", "set"}


class Finding:
    def __init__(self, level, code, line, message, fix=""):
        self.level = level      # 'error' or 'warning'
        self.code = code
        self.line = line
        self.message = message
        self.fix = fix

    def __str__(self):
        where = "line %d" % self.line if self.line else "file"
        text = "%s  %s  [%s] %s" % (self.level.upper(), where, self.code, self.message)
        return text + ("\n         Fix: " + self.fix if self.fix else "")


def quote(string, limit=30):
    return '"%s"' % (string if len(string) <= limit else string[:limit - 3] + "...")


def describe(drawing, shape):
    label = drawing.label_of(shape)
    kind = "circle" if shape.circle else "box"
    return "the %s %s" % (kind, quote(label)) if label else "the %s of line %d" % (kind, shape.line)


def style_state(drawing):
    """('light' | 'dark' | 'colour' | 'other' | 'none', list of lines that differ from the guide)."""
    block = drawing.style()
    if block is None:
        return "none", []
    lines = skill.style_lines(block)
    lines = [line for line in lines if line.startswith(".")]
    for name, expected in (("light", skill.light_style()), ("dark", skill.dark_style())):
        expected = [line for line in expected if line.startswith(".")]
        if lines == expected:
            return name, []
        if len(lines) == len(expected):
            different = [(a, b) for a, b in zip(lines, expected) if a != b]
            if name == "light" and len(different) == 1 and different[0][0].startswith(".ts-main") and \
                    re.sub(r"fill:\s*#[0-9a-fA-F]{3,8}", "fill: #d6d6d6", different[0][0]) == different[0][1]:
                return "colour", []
    expected = [line for line in skill.light_style() if line.startswith(".")]
    wrong = [line for line in lines if line not in expected] + \
            ["(missing) " + line for line in expected if line.split("{")[0] not in [l.split("{")[0] for l in lines]]
    return "other", wrong


def check_structure(drawing, findings, own_name=None):
    root = drawing.root
    add = lambda *args: findings.append(Finding(*args))
    if root.tag != "svg":
        add("error", "root", root.line, "The file does not start with an <svg> element.", "Start again from an example.")
        return
    box = svgdoc.numbers(root.attrs.get("viewBox", ""))
    if len(box) != 4 or box[0] != 0 or box[1] != 0:
        add("error", "size", root.line, 'viewBox must be "0 0 WIDTH HEIGHT".', 'Write viewBox="0 0 640 380" with your size.')
    else:
        for name, value in (("width", box[2]), ("height", box[3])):
            if svgdoc.number(root.attrs.get(name), -1) != value:
                add("error", "size", root.line, "%s is %s but the viewBox says %s." % (name, root.attrs.get(name), short(value)),
                    "Run: ts.py fix FILE")
    if "ts" not in root.classes:
        add("error", "root", root.line, 'The <svg> element must have class="ts".', "Run: ts.py fix FILE")
    titles = skill.example_titles()
    for tag in ("title", "desc"):
        node = next((n for n in root.children if n.tag == tag), None)
        if node is None or not node.text():
            add("error", "title", root.line, "There is no <%s>." % tag, "Add it as in the example: it says what the schematic shows.")
        elif tag == "title" and node.text() in titles and titles[node.text()] != own_name:
            add("error", "title", node.line, "The <title> is still the one of %s." % titles[node.text()],
                "Write the title and the <desc> of your schematic.")

    state, wrong = style_state(drawing)
    if state == "none":
        add("error", "style", root.line, "There is no <style> block.", "Run: ts.py fix FILE")
    elif state == "other":
        add("error", "style", root.find("style").line,
            "The style block is not the one of the style guide. First difference: %s" % (wrong[0] if wrong else "the order"),
            "Run: ts.py fix FILE   (it puts the block back, and keeps a colour of .ts-main)")

    known = skill.known_classes()
    in_defs_ids = set()
    for node in root.iter():
        if node.tag in FORBIDDEN_TAGS:
            add("error", "loads", node.line, "<%s> is not allowed: a schematic loads nothing and nothing moves." % node.tag,
                "Delete it.")
        if node is root or node.tag in ("style", "title", "desc"):
            continue
        look = sorted(LOOK_ATTRIBUTES & set(node.attrs))
        if look:
            add("error", "look", node.line, "<%s> sets %s itself." % (node.tag, ", ".join(look)),
                "Delete the attribute and use a class: ts-wire, ts-part, ts-main, ts-tool, ts-thin, ts-ref, ts-text...")
        for name in node.classes:
            if name not in known:
                add("error", "class", node.line, 'The class "%s" does not exist.' % name,
                    "Use one of: " + ", ".join(sorted(known - {"ts"})))
        href = node.attrs.get("href")
        if href is not None and not href.startswith("#"):
            add("error", "loads", node.line, 'href="%s" points outside the file.' % href, "Delete it.")
        if "id" in node.attrs:
            if node.tag == "defs" or node.inside("defs"):
                in_defs_ids.add(node.attrs["id"])
            else:
                add("error", "id", node.line, 'id="%s" is outside <defs>.' % node.attrs["id"], "Delete the id.")
        if "transform" in node.attrs and node.tag != "use" and not node.inside("defs") and \
                node.tag not in ("pattern", "marker"):
            add("warning", "transform", node.line, "<%s> has a transform. A transform is only for a symbol placed with <use>." % node.tag,
                "Compute the points of the shape instead.")

    # What is used must be defined
    symbols = skill.template_symbols()
    for node in root.iter():
        if node.tag == "use":
            name = node.attrs.get("href", "").lstrip("#")
            if name not in drawing.ids:
                hint = "Run: ts.py fix FILE   (it adds the symbol)" if name in symbols else \
                    "This symbol does not exist. The symbols are: " + ", ".join(sorted(s for s in symbols if not s.startswith("ts-")))
                add("error", "symbol", node.line, 'The symbol "#%s" is not defined in <defs>.' % name, hint)
    classes = set()
    for node in root.iter():
        classes |= set(node.classes)
    needs = {"ts-arrow": {"ts-flow", "ts-dim"}, "ts-hatch": {"ts-hatch"}}
    for name, users in needs.items():
        if classes & users and name not in drawing.ids:
            add("error", "symbol", root.line, 'The class %s needs the definition "%s" in <defs>, and it is missing.'
                % (", ".join(sorted(classes & users)), name), "Run: ts.py fix FILE   (it adds the definition)")
    for node in root.iter():
        for attribute in ("marker-end", "marker-start", "marker-mid"):
            found = re.match(r"url\(#([^)]+)\)", node.attrs.get(attribute, ""))
            if found and found.group(1) not in drawing.ids:
                add("error", "symbol", node.line, '%s uses "#%s" and it is not defined.' % (attribute, found.group(1)),
                    "Run: ts.py fix FILE")

    paper = drawing.paper()
    if paper is None:
        add("error", "frame", root.line, "The first shape must be the frame: a rectangle of class ts-paper.",
            "Run: ts.py fix FILE")
    elif len(box) == 4:
        got = tuple(svgdoc.number(paper.attrs.get(k), -1) for k in ("x", "y", "width", "height"))
        if got != (0.5, 0.5, box[2] - 1, box[3] - 1):
            add("error", "frame", paper.line, "The frame does not fit the size %s by %s." % (short(box[2]), short(box[3])),
                "Run: ts.py fix FILE")


def check_layout(drawing, findings):
    add = lambda *args: findings.append(Finding(*args))
    width, height = drawing.width, drawing.height
    texts = drawing.texts
    shapes = [s for s in drawing.shapes if "ts-paper" not in s.classes]
    boxes = [s for s in shapes if s.is_box]

    # 1. Nothing goes out of the frame
    for item in drawing.items:
        if "ts-paper" in item.classes or not item.bbox:
            continue
        x0, y0, x1, y1 = item.bbox
        out = max(-x0, -y0, x1 - width, y1 - height)
        near = min(x0, y0, width - x1, height - y1)
        what = "The text %s" % quote(item.string) if item.kind == "text" else "A <%s>" % item.node.tag
        if out > 0.5:
            add("error", "outside", item.line, "%s goes %s out of the drawing (%s by %s)." % (what, short(math.ceil(out)), short(width), short(height)),
                "Move it, or make the drawing larger. Then run: ts.py frame FILE")
        elif near < 7.5 and item.kind == "text":
            add("warning", "margin", item.line, "%s is %s from the frame." % (what, short(max(0, math.floor(near)))),
                "Leave 20 around the drawing. Run: ts.py frame FILE")

    # 2. A text stays in its box
    container = {}
    for text in texts:
        centre = ((text.bbox[0] + text.bbox[2]) / 2, text.y - 0.3 * text.size)
        around = [b for b in boxes if svgdoc.contains(b, centre) and (b.use is None or b.use is text.use)]
        if not around:
            continue
        box = min(around, key=lambda b: svgdoc.area(b.bbox))
        container[id(text)] = box
        spans = [svgdoc.span_at(box, y) for y in (text.y - 0.6 * text.size, text.y - 0.1 * text.size)]
        if None in spans:
            limits = (box.bbox[0], box.bbox[2])
        else:
            limits = (max(s[0] for s in spans), min(s[1] for s in spans))
        room = limits[1] - limits[0]
        over = max(limits[0] - text.bbox[0], text.bbox[2] - limits[1])
        what = "circle" if box.circle else "box"
        if over > 1:
            if text.width > room - 4:
                add("error", "overflow", text.line, "The text %s is about %s wide and its %s has room for %s."
                    % (quote(text.string), short(round(text.width)), what, short(round(room))),
                    "Make the %s at least %s wide, or use fewer words, or two lines." % (what, short(20 * math.ceil((text.width + 20) / 20))))
            else:
                add("error", "overflow", text.line, "The text %s goes %s out of its %s on the %s."
                    % (quote(text.string), short(math.ceil(over)), what, "left" if limits[0] - text.bbox[0] > text.bbox[2] - limits[1] else "right"),
                    "It fits: move its x. The %s goes from x=%s to x=%s." % (what, short(round(limits[0])), short(round(limits[1]))))
        elif over > -3 and "ts-tag" not in box.classes and text.width > 14:
            add("warning", "tight", text.line, "The text %s touches the side of its %s." % (quote(text.string), what),
                "Leave about 8 on each side: make the %s at least %s wide." % (what, short(20 * math.ceil((text.width + 16) / 20))))

    # 3. Two texts are not at the same place
    for index, first in enumerate(texts):
        for second in texts[index + 1:]:
            if first.use is not None and first.use is second.use:
                continue
            w, h = svgdoc.overlap(first.core, second.core)
            if w > 1.5 and h > 1.5:
                add("error", "overlap", second.line, "The text %s is on the text %s (line %d)."
                    % (quote(second.string), quote(first.string), first.line),
                    "Move one of them: they share %s by %s." % (short(math.ceil(w)), short(math.ceil(h))))

    # 4. A text is not on a line
    for text in texts:
        own = container.get(id(text))
        if own is not None and "ts-tag" in own.classes:
            continue                    # a number in its small circle: the circle hides what is under it
        core = (text.core[0] + 1, text.core[1] + 1, text.core[2] - 1, text.core[3] - 1)
        if core[2] <= core[0]:
            continue
        for shape in shapes:
            if shape is own or "ts-light" in shape.classes or (shape.use is not None and shape.use is text.use):
                continue
            if not (shape.is_line or shape.is_box):
                continue
            w, h = svgdoc.overlap(core, shape.bbox)
            if w < 0 or h < 0:
                continue
            crossed = sum(svgdoc.clip_length(a, b, core) for a, b, _ in shape.segments())
            if crossed > 2.5:
                kind = "the side of " + describe(drawing, shape) if shape.is_box else "a line (line %d)" % shape.line
                add("error", "on-line", text.line, "The text %s is on %s." % (quote(text.string), kind),
                    "Move the text beside the line: it covers x=%s to %s, y=%s to %s."
                    % (short(round(text.bbox[0])), short(round(text.bbox[2])), short(round(text.bbox[1])), short(round(text.bbox[3]))))
                break

    # 5. An arrow ends on something
    targets = [s for s in shapes if (s.is_box or "ts-dot" in s.classes) and any(c for _, c, _ in s.outlines)]
    lines = [s for s in shapes if s.is_line and "ts-light" not in s.classes]
    for arrow in shapes:
        if not arrow.has_arrow or arrow.use is not None:
            continue
        for points, closed, _ in arrow.outlines:
            if closed or len(points) < 2:
                continue
            # An arrow drawn from the inside of a shape is a vector on a body, not a link between two boxes
            if any(svgdoc.contains(t, points[0]) and svgdoc.distance_to_outline(t, points[0]) > 1.6 and
                   not svgdoc.contains(t, points[-1]) for t in targets if "ts-dot" not in t.classes):
                continue
            for end, other, word in ((points[-1], points[0], "ends"), (points[0], points[-1], "starts")):
                if word == "starts" and "marker-start" not in arrow.node.attrs and "ts-dim" not in arrow.classes:
                    level = "warning"
                else:
                    level = "error"
                best = None
                for target in targets:
                    distance = svgdoc.distance_to_outline(target, end)
                    inside = svgdoc.contains(target, end) and distance > 1.6
                    if inside and svgdoc.contains(target, other):
                        continue        # the whole arrow is in this shape: it is a container
                    rank = (not inside, distance)
                    if best is None or rank < best[3]:
                        best = (distance, inside, target, rank)
                if best is None or best[0] <= 1.6 or (best[0] > 14 and not best[1]):
                    continue
                best = best[:3]
                distance, inside, target = best
                if "ts-dot" in target.classes and inside:
                    continue
                on_line = any(svgdoc.distance_to_segment(end, a, b) <= 1.6
                              for line in lines if line is not arrow for a, b, _ in line.segments())
                if on_line and not inside:
                    continue
                if "ts-tag" in target.classes or "ts-dot" in target.classes:
                    continue
                add(level, "arrow", arrow.line, "The arrow %s %s %s %s."
                    % (word, short(round(distance)), "inside" if inside else "away from", describe(drawing, target)),
                    "Make it %s on the side of the shape: this end is at (%s, %s)." % ("end" if word == "ends" else "start", short(end[0]), short(end[1])))

    # 6. A wire that should be straight is straight
    for shape in shapes:
        if not shape.classes & {"ts-wire", "ts-flow", "ts-dim"} or shape.use is not None:
            continue
        segments = list(shape.segments())
        if len(segments) > 8:
            continue
        for a, b, straight in segments:
            dx, dy = abs(b[0] - a[0]), abs(b[1] - a[1])
            if straight and ((0 < dx <= 3 and dy >= 15) or (0 < dy <= 3 and dx >= 15)):
                add("warning", "straight", shape.line, "A line goes from (%s, %s) to (%s, %s): it is almost straight, but not quite."
                    % (short(a[0]), short(a[1]), short(b[0]), short(b[1])), "Use the same x or the same y at both ends.")

    # 7. Two boxes do not cover each other in part
    plain = [b for b in boxes if b.use is None and "ts-tag" not in b.classes and not b.circle and b.node.tag == "rect"]
    for index, first in enumerate(plain):
        for second in plain[index + 1:]:
            w, h = svgdoc.overlap(first.bbox, second.bbox)
            if w <= 2 or h <= 2:
                continue
            a, b = first.bbox, second.bbox
            nested = (a[0] <= b[0] + 0.5 and a[1] <= b[1] + 0.5 and a[2] >= b[2] - 0.5 and a[3] >= b[3] - 0.5) or \
                     (b[0] <= a[0] + 0.5 and b[1] <= a[1] + 0.5 and b[2] >= a[2] - 0.5 and b[3] >= a[3] - 0.5)
            if not nested:
                add("warning", "boxes", second.line, "%s covers a part of %s (line %d)."
                    % (describe(drawing, second).capitalize(), describe(drawing, first), first.line),
                    "Move one: they share %s by %s." % (short(round(w)), short(round(h))))

    # 8. The drawing is in the middle of its frame
    content = content_box(drawing)
    if content and width and height:
        key = key_line(drawing)
        left, top, right, bottom = content[0], content[1], width - content[2], height - content[3]
        if key:
            above = [i.bbox[3] for i in drawing.items if i.bbox and "ts-paper" not in i.classes and i.bbox[3] <= key[1] and i is not key[0]]
            bottom = top if not above else key[1] - max(above) + (top - 20 if top > 40 else 0)
        if min(left, right) >= 0 and abs(left - right) > 100:
            add("warning", "centre", drawing.root.line, "The drawing is not in the middle: %s free on the left, %s on the right."
                % (short(round(left)), short(round(right))), "Run: ts.py frame FILE")
        if min(top, bottom) >= 0 and abs(top - bottom) > 100:
            add("warning", "centre", drawing.root.line, "The drawing is not in the middle: %s free at the top, %s at the bottom."
                % (short(round(top)), short(round(bottom))), "Run: ts.py frame FILE")


def key_line(drawing):
    """The light line above the key, if the drawing has a key: the item, and its y."""
    found = None
    for shape in drawing.shapes:
        if "ts-light" not in shape.classes or shape.use is not None or len(shape.outlines) != 1:
            continue
        points = shape.outlines[0][0]
        if len(points) == 2 and points[0][1] == points[1][1] and abs(points[1][0] - points[0][0]) >= 0.6 * drawing.width:
            y = points[0][1]
            below = [i for i in drawing.items if i.bbox and i is not shape and "ts-paper" not in i.classes and i.bbox[1] >= y]
            above = [i for i in drawing.items if i.bbox and i is not shape and "ts-paper" not in i.classes and i.bbox[3] <= y]
            if below and above and all(i.bbox[3] <= y + 60 for i in below) and (found is None or y > found[1]):
                found = (shape, y)
    return found


def content_box(drawing):
    """The box around everything that is drawn, without the frame and without the line of the key."""
    key = key_line(drawing)
    boxes = [i.bbox for i in drawing.items if i.bbox and "ts-paper" not in i.classes and not (key and i is key[0])]
    if not boxes:
        return None
    return (min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes))


_EXAMPLE_TEXTS = {}


def example_texts():
    """For each example: the set of its texts with their places."""
    if not _EXAMPLE_TEXTS:
        for path in sorted(skill.ASSETS.glob("example-*.svg")):
            try:
                drawing = svgdoc.Drawing(path.read_bytes())
            except svgdoc.ParseError:
                continue
            _EXAMPLE_TEXTS[path.name] = {(t.string, round(t.x), round(t.y)) for t in drawing.texts if t.use is None}
    return _EXAMPLE_TEXTS


def check_leftover(drawing, findings, own_name=None):
    """A schematic must not still be the example that it was copied from."""
    words = [t for t in drawing.texts if t.use is None and len(t.string) >= 2 and any(c.isalpha() for c in t.string)]
    if len(words) < 3:
        return
    best = None
    for name, texts in example_texts().items():
        if name == own_name:
            return
        same = [t for t in words if (t.string, round(t.x), round(t.y)) in texts]
        if best is None or len(same) > len(best[1]):
            best = (name, same)
    if best and len(best[1]) >= 3 and len(best[1]) >= 0.6 * len(words):
        name, same = best
        findings.append(Finding("error", "example", same[0].line,
                                "%d of the %d texts are still the ones of %s: %s."
                                % (len(same), len(words), name, ", ".join(quote(t.string, 20) for t in same[:5])),
                                "The file is still the example. Replace its boxes, lines and texts with the things "
                                "of the request, and delete what the request does not have."))


def check(source, own_name=None):
    """All the findings for the bytes of one file."""
    findings = []
    try:
        drawing = svgdoc.Drawing(source)
    except svgdoc.ParseError as error:
        return None, [Finding("error", "xml", error.line, "The file is not well formed: %s (column %d)." % (error, error.column),
                              "Look at this line: a tag is not closed, a quote is missing, or a & is not written &amp;.")]
    check_structure(drawing, findings, own_name)
    if drawing.root.tag == "svg":
        check_layout(drawing, findings)
        check_leftover(drawing, findings, own_name)
    findings.sort(key=lambda f: (f.level != "error", f.line or 0))
    return drawing, findings
