"""Changes a schematic without typing it again: repair it, move a part of it, fit its frame, make it dark."""

import math
import re

from . import check, skill, svgdoc
from .svgdoc import short


def _apply(source, edits):
    """Apply (start, end, new bytes) edits to the source."""
    for start, end, new in sorted(edits, key=lambda e: e[0], reverse=True):
        source = source[:start] + new + source[end:]
    return source


def _set_attributes(source, node, values):
    """The edit that sets attributes in the start tag of a node."""
    tag = source[node.start:node.tag_end].decode("utf-8")
    for name, value in values.items():
        pattern = re.compile(r'(\s)%s="[^"]*"' % re.escape(name))
        if pattern.search(tag):
            tag = pattern.sub(lambda m: '%s%s="%s"' % (m.group(1), name, value), tag, count=1)
        else:
            close = "/>" if tag.rstrip().endswith("/>") else ">"
            tag = tag.rstrip()[:-len(close)].rstrip() + ' %s="%s"%s' % (name, value, close)
    return (node.start, node.tag_end, tag.encode("utf-8"))


def _line_start(source, index):
    return source.rfind(b"\n", 0, index) + 1


# ---------------------------------------------------------------------------------------------------------------
# fix

def _style_text(lines):
    return "\n" + "".join("    %s\n" % line for line in lines) + "  "


def fix(source):
    """Repair what a machine can repair. Returns (new source, list of what was done)."""
    done = []
    for _ in range(12):
        drawing = svgdoc.Drawing(source)
        step = _fix_once(drawing, source)
        if step is None:
            break
        source, what = step
        done.append(what)
    return source, done


def _fix_once(drawing, source):
    root = drawing.root
    # The style block
    state, _ = check.style_state(drawing)
    style = root.find("style")
    if state in ("other", "none"):
        old = drawing.style() or ""
        dark = bool(re.search(r"\.ts-paper\s*\{[^}]*fill:\s*#(111111|000000|000)\b", old))
        lines = skill.dark_style() if dark else skill.light_style()
        colour = re.search(r"\.ts-main\s*\{[^}]*?fill:\s*(#[0-9a-fA-F]{3,8})", old)
        if colour and not dark and colour.group(1).lower() != "#d6d6d6":
            lines = [re.sub(r"fill: #d6d6d6", "fill: " + colour.group(1), line) if line.startswith(".ts-main") else line
                     for line in lines]
        block = _style_text(lines).encode("utf-8")
        if style is not None:
            close = source.rfind(b"</style", style.tag_end, style.end)
            return _apply(source, [(style.tag_end, close, block)]), "put the style block of the style guide back"
        anchor = next((n for n in reversed(root.children) if n.tag in ("title", "desc")), None)
        at = anchor.end if anchor else root.tag_end
        return _apply(source, [(at, at, b"\n  <style>" + block + b"</style>")]), "added the style block"

    # The <svg> element
    box = svgdoc.numbers(root.attrs.get("viewBox", ""))
    values = {}
    if len(box) != 4:
        w, h = svgdoc.number(root.attrs.get("width"), 640), svgdoc.number(root.attrs.get("height"), 380)
        box = [0, 0, w, h]
        values["viewBox"] = "0 0 %s %s" % (short(w), short(h))
    for name, value in (("width", box[2]), ("height", box[3])):
        if svgdoc.number(root.attrs.get(name), -1) != value:
            values[name] = short(value)
    if "ts" not in root.classes:
        values["class"] = " ".join(["ts"] + root.classes)
    if "xmlns" not in root.attrs:
        values["xmlns"] = "http://www.w3.org/2000/svg"
    if values:
        return _apply(source, [_set_attributes(source, root, values)]), "set %s on <svg>" % ", ".join(sorted(values))

    # The definitions that are missing
    symbols = skill.template_symbols()
    wanted = []
    classes = set()
    for node in root.iter():
        classes |= set(node.classes)
        if node.tag == "use":
            wanted.append(node.attrs.get("href", "").lstrip("#"))
        for attribute in ("marker-end", "marker-start", "marker-mid"):
            found = re.match(r"url\(#([^)]+)\)", node.attrs.get(attribute, ""))
            if found:
                wanted.append(found.group(1))
    if classes & {"ts-flow", "ts-dim"}:
        wanted.append("ts-arrow")
    if "ts-hatch" in classes:
        wanted.append("ts-hatch")
    missing = [name for name in dict.fromkeys(wanted) if name not in drawing.ids and name in symbols]
    if missing:
        text = "".join("\n" + symbols[name] for name in missing).encode("utf-8")
        defs = drawing.defs()
        if defs:
            node = defs[0]
            if source[node.start:node.end].rstrip().endswith(b"/>"):
                return _apply(source, [(node.start, node.end, b"<defs>" + text + b"\n  </defs>")]), \
                    "added to <defs>: " + ", ".join(missing)
            close = source.rfind(b"</defs", node.tag_end, node.end)
            at = _line_start(source, close)
            if source[at:close].strip():
                at = close
            return _apply(source, [(at, at, text.lstrip(b"\n") + b"\n")]), "added to <defs>: " + ", ".join(missing)
        at = style.end if style is not None else root.tag_end
        return _apply(source, [(at, at, b"\n\n  <defs>" + text + b"\n  </defs>")]), "added <defs> with: " + ", ".join(missing)

    # The frame
    paper = drawing.paper()
    size = {"x": "0.5", "y": "0.5", "width": short(box[2] - 1), "height": short(box[3] - 1)}
    if paper is None:
        other = next((n for n in root.iter() if n.tag == "rect" and "ts-paper" in n.classes and not n.inside("defs")), None)
        edits = []
        if other is not None:
            start = _line_start(source, other.start)
            edits.append((start if not source[start:other.start].strip() else other.start, other.end + (source[other.end:other.end + 1] == b"\n"), b""))
        anchor = next((n for n in reversed(root.children) if n.tag in ("title", "desc", "style", "defs")), None)
        at = anchor.end if anchor else root.tag_end
        edits.append((at, at, ('\n  <rect class="ts-paper" x="0.5" y="0.5" width="%s" height="%s"/>' % (size["width"], size["height"])).encode()))
        return _apply(source, edits), "put the frame first"
    if any(paper.attrs.get(k) != v for k, v in size.items()):
        return _apply(source, [_set_attributes(source, paper, size)]), "fitted the frame to the size"
    return None


# ---------------------------------------------------------------------------------------------------------------
# move

def shift_path(d, dx, dy):
    out = []
    first = True
    for letter, a in svgdoc.path_commands(d):
        upper = letter.upper()
        absolute = letter.isupper() or (first and upper == "M")
        a = list(a)
        if absolute:
            if upper == "H":
                a[0] += dx
            elif upper == "V":
                a[0] += dy
            elif upper == "A":
                a[5] += dx
                a[6] += dy
            else:
                for index in range(0, len(a), 2):
                    a[index] += dx
                    a[index + 1] += dy
        if upper == "A":
            text = "%s,%s %s %s %s %s,%s" % tuple(short(v) for v in a)
        elif upper in "HVZ":
            text = " ".join(short(v) for v in a)
        else:
            text = " ".join("%s,%s" % (short(a[i]), short(a[i + 1])) for i in range(0, len(a), 2))
        out.append(letter + text)
        first = False
    return " ".join(out)


def _shift_edits(source, node, dx, dy, edits):
    a = node.attrs
    plus = lambda name, delta: short(svgdoc.number(a.get(name)) + delta)
    if "transform" in a and node.tag != "use" or (node.tag == "use" and "transform" in a):
        found = re.match(r"\s*translate\(\s*([-+.\deE]+)[\s,]*([-+.\deE]+)?\s*\)(.*)", a["transform"], re.S)
        if found:
            new = "translate(%s %s)%s" % (short(float(found.group(1)) + dx), short(float(found.group(2) or 0) + dy), found.group(3))
        else:
            new = "translate(%s %s) %s" % (short(dx), short(dy), a["transform"])
        edits.append(_set_attributes(source, node, {"transform": new}))
        return
    if node.tag == "g":
        for child in node.children:
            _shift_edits(source, child, dx, dy, edits)
    elif node.tag in ("rect", "use", "text", "tspan"):
        values = {}
        if node.tag != "tspan" or "x" in a:
            values["x"] = plus("x", dx)
        if node.tag != "tspan" or "y" in a:
            values["y"] = plus("y", dy)
        if values:
            edits.append(_set_attributes(source, node, values))
        if node.tag == "text":
            for child in node.children:
                _shift_edits(source, child, dx, dy, edits)
    elif node.tag in ("circle", "ellipse"):
        edits.append(_set_attributes(source, node, {"cx": plus("cx", dx), "cy": plus("cy", dy)}))
    elif node.tag == "line":
        edits.append(_set_attributes(source, node, {"x1": plus("x1", dx), "x2": plus("x2", dx), "y1": plus("y1", dy), "y2": plus("y2", dy)}))
    elif node.tag in ("polyline", "polygon"):
        v = svgdoc.numbers(a.get("points", ""))
        points = " ".join("%s,%s" % (short(v[i] + dx), short(v[i + 1] + dy)) for i in range(0, len(v) - 1, 2))
        edits.append(_set_attributes(source, node, {"points": points}))
    elif node.tag == "path":
        edits.append(_set_attributes(source, node, {"d": shift_path(a.get("d", ""), dx, dy)}))


def drawn_nodes(drawing):
    """The elements of the drawing itself: not the title, the style, the definitions or the frame."""
    paper = drawing.paper()
    return [n for n in drawing.root.children if n.tag not in ("title", "desc", "style", "defs") and n is not paper]


def move(source, dx, dy, first=None, last=None):
    """Move by (dx, dy) every element that starts on the lines first..last, or everything. Returns (source, count)."""
    drawing = svgdoc.Drawing(source)
    nodes = []

    def pick(node):
        for child in node.children:
            if first is None or first <= child.line <= last:
                nodes.append(child)
            elif child.tag == "g" and "transform" not in child.attrs:
                pick(child)

    for top in drawn_nodes(drawing):
        if first is None or first <= top.line <= last:
            nodes.append(top)
        elif top.tag == "g" and "transform" not in top.attrs:
            pick(top)
    edits = []
    for node in nodes:
        _shift_edits(source, node, dx, dy, edits)
    return _apply(source, edits), len(nodes)


# ---------------------------------------------------------------------------------------------------------------
# frame

def frame(source, margin=20):
    """Fit the frame to the drawing, with the same free space on both sides. Returns (source, report lines)."""
    drawing = svgdoc.Drawing(source)
    key = check.key_line(drawing)
    key_y = key[1] if key else None
    content, key_nodes, key_boxes, boxes = [], [], [], []
    for node in drawn_nodes(drawing):
        items = [i for i in drawing.items if i.bbox and (i.node is node or i.use is node or _under(i.use or i.node, node))]
        if key and node is key[0].node:
            continue
        if key and items and all(i.bbox[1] >= key_y for i in items):
            key_nodes.append(node)
            key_boxes += [i.bbox for i in items]
        else:
            content.append(node)
            boxes += [i.bbox for i in items]
    if not boxes:
        return source, ["Nothing is drawn yet: the frame is not changed."]
    x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    # Move only when it is needed, and by a multiple of 20, so that the drawing stays on its grid
    dx = 0 if margin - 6 <= x0 < margin + 40 else 20 * math.ceil((margin - x0) / 20 - 1e-9)
    dy = 0 if margin - 6 <= y0 < margin + 40 else 20 * math.ceil((margin - y0) / 20 - 1e-9)
    left, top = x0 + dx, y0 + dy
    width = math.ceil(x1 + dx + left)
    report = []
    edits_source = source
    if key_boxes:
        key_width = max(b[2] for b in key_boxes) - min(b[0] for b in key_boxes)
        if key_width + 40 > width:
            extra = 20 * math.ceil((key_width + 40 - width) / 40)
            dx += extra
            width += 2 * extra
        new_key_y = 20 * math.ceil((y1 + dy + 20) / 20 - 1e-9)
        height = new_key_y + 50
        key_dx = round(width / 2 - (min(b[0] for b in key_boxes) + max(b[2] for b in key_boxes)) / 2)
        key_dy = new_key_y - key_y
    else:
        height = math.ceil(y1 + dy + top)
    width += width % 2
    height += height % 2

    # Edits are made on the lines of the file, so compute them all on the same parse
    edits = []
    for node in content:
        if dx or dy:
            _shift_edits(source, node, dx, dy, edits)
    if key_boxes:
        for node in key_nodes:
            if key_dx or key_dy:
                _shift_edits(source, node, key_dx, key_dy, edits)
        edits.append(_set_attributes(source, key[0].node, {"d": "M20,%s H%s" % (short(new_key_y), short(width - 20))}))
    root = drawing.root
    edits.append(_set_attributes(source, root, {"viewBox": "0 0 %d %d" % (width, height), "width": str(width), "height": str(height)}))
    paper = drawing.paper()
    if paper is not None:
        edits.append(_set_attributes(source, paper, {"x": "0.5", "y": "0.5", "width": short(width - 1), "height": short(height - 1)}))
    edits_source = _apply(source, edits)
    report.append("The drawing is now %d by %d (it was %s by %s)." % (width, height, short(drawing.width), short(drawing.height)))
    if dx or dy:
        report.append("Everything moved by %+d in x and %+d in y. If the GRID comment gives positions, update it."
                      % (dx, dy))
    else:
        report.append("Nothing moved: only the size changed.")
    return edits_source, report


def _under(node, ancestor):
    while node is not None:
        if node is ancestor:
            return True
        node = node.parent
    return False


# ---------------------------------------------------------------------------------------------------------------
# dark

def dark(source):
    drawing = svgdoc.Drawing(source)
    style = drawing.root.find("style")
    if style is None:
        raise ValueError("there is no <style> block: run 'ts.py fix' first")
    close = source.rfind(b"</style", style.tag_end, style.end)
    return _apply(source, [(style.tag_end, close, _style_text(skill.dark_style()).encode("utf-8"))])
