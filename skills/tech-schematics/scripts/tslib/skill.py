"""The files of the skill that the scripts read: the style guide, the template and the examples."""

import re
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent.parent
ASSETS = SKILL / "assets"
REFERENCES = SKILL / "references"


def _css_blocks():
    text = (REFERENCES / "style-guide.md").read_text(encoding="utf-8")
    return re.findall(r"```css\n(.*?)```", text, re.S)


def style_lines(block):
    """The rules of a style block, one for each line, without the spaces around them."""
    return [line.strip() for line in block.splitlines() if line.strip()]


def light_style():
    return style_lines(_css_blocks()[0])


def dark_style():
    return style_lines(_css_blocks()[1])


def known_classes():
    return {line.split("{")[0].strip().lstrip(".") for line in light_style() if line.startswith(".")}


def template():
    return (ASSETS / "template.svg").read_text(encoding="utf-8")


def template_symbols():
    """Each definition of the template: id -> its text, with the comment above it."""
    body = re.search(r"<defs>\n(.*?)\n  </defs>", template(), re.S).group(1)
    symbols = {}
    for block in re.split(r"\n(?=    <!--)", body):
        found = re.search(r"\bid=\"([^\"]+)\"", block)
        if found:
            symbols[found.group(1)] = block.rstrip()
    return symbols


def examples():
    """type -> the list of its example files."""
    found = {}
    for path in sorted(ASSETS.glob("example-*.svg")):
        found.setdefault(path.stem.split("-")[1], []).append(path)
    return found


def best_for(kind):
    path = REFERENCES / ("type-%s.md" % kind)
    if not path.exists():
        return ""
    found = re.search(r"\*\*Best for:\*\*\s*(.*?)\n\s*\n", path.read_text(encoding="utf-8"), re.S)
    return re.sub(r"\s+", " ", found.group(1)).strip() if found else ""


def example_titles():
    """The <title> of the template and of every example: a schematic must not keep one."""
    titles = {}
    for path in sorted(ASSETS.glob("*.svg")):
        found = re.search(r"<title[^>]*>(.*?)</title>", path.read_text(encoding="utf-8"), re.S)
        if found:
            titles[found.group(1).strip()] = path.name
    return titles
