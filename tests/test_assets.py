"""Checks of the files of the skill. Standard library only.

Run from the root of the repository:

    python3 -m unittest discover -s tests -v
"""

import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "tech-schematics"
ASSETS = SKILL / "assets"
REFERENCES = SKILL / "references"

SVG_FILES = sorted(ASSETS.glob("*.svg"))
HTML_FILES = sorted(ASSETS.glob("*.html"))
SVG_NS = "{http://www.w3.org/2000/svg}"

# Attributes that set a look on one element. The look belongs to the style block.
LOOK_ATTRIBUTES = {"style", "fill", "stroke", "stroke-width", "font-family", "font-size", "font-weight", "color",
                   "opacity", "fill-opacity", "stroke-opacity", "stroke-dasharray"}


def style_block_of_guide():
    """The CSS of the first css block of the style guide, one rule per line."""
    text = (REFERENCES / "style-guide.md").read_text(encoding="utf-8")
    block = re.search(r"```css\n(.*?)```", text, re.S).group(1)
    return [line.strip() for line in block.splitlines() if line.strip()]


def style_block_of(svg_text):
    block = re.search(r"<style>(.*?)</style>", svg_text, re.S).group(1)
    return [line.strip() for line in block.splitlines() if line.strip()]


def svg_of_page(html_text):
    """The <svg> element of an HTML page, as text."""
    return re.search(r"<svg.*?</svg>", html_text, re.S).group(0)


class Assets(unittest.TestCase):
    def test_there_are_assets(self):
        self.assertTrue(SVG_FILES, "no .svg file in assets/")
        self.assertTrue(HTML_FILES, "no .html file in assets/")

    def test_each_file_has_its_twin(self):
        self.assertEqual([f.stem for f in SVG_FILES], [f.stem for f in HTML_FILES])

    def test_twins_hold_the_same_drawing(self):
        for page in HTML_FILES:
            with self.subTest(file=page.name):
                drawing = page.with_suffix(".svg").read_text(encoding="utf-8").strip()
                self.assertEqual(svg_of_page(page.read_text(encoding="utf-8")), drawing)

    def test_svg_files_are_well_formed(self):
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                root = ET.parse(drawing).getroot()
                self.assertEqual(root.tag, SVG_NS + "svg")
                self.assertEqual(root.get("class"), "ts")
                for name in ("viewBox", "width", "height", "role"):
                    self.assertIsNotNone(root.get(name), f"<svg> has no {name}")
                self.assertIsNotNone(root.find(SVG_NS + "title"), "no <title>")
                self.assertIsNotNone(root.find(SVG_NS + "desc"), "no <desc>")

    def test_files_load_nothing(self):
        for file in SVG_FILES + HTML_FILES:
            with self.subTest(file=file.name):
                text = file.read_text(encoding="utf-8")
                self.assertNotIn("<script", text.lower())
                self.assertNotIn("@import", text)
                self.assertNotIn("<link", text.lower())
                self.assertNotIn("<image", text.lower())
                self.assertNotIn("<img", text.lower())
                self.assertNotIn("<iframe", text.lower())
                # A reference inside the file starts with #. The only address allowed is the SVG namespace.
                addresses = set(re.findall(r"https?://[^\s\"')]+", text))
                self.assertLessEqual(addresses, {"http://www.w3.org/2000/svg"})
                for target in re.findall(r"(?:href|src)=\"([^\"]*)\"", text):
                    self.assertTrue(target.startswith("#"), f"{target} is not inside the file")
                for target in re.findall(r"url\(([^)]*)\)", text):
                    self.assertTrue(target.startswith("#"), f"url({target}) is not inside the file")

    def test_files_have_the_style_of_the_guide(self):
        expected = style_block_of_guide()
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                self.assertEqual(style_block_of(drawing.read_text(encoding="utf-8")), expected)

    def test_style_has_no_parent_selector(self):
        for line in style_block_of_guide():
            if line.startswith("/*"):
                continue
            selector = line.split("{")[0].strip()
            self.assertRegex(selector, r"^\.ts(-[a-z]+)?$", f"{selector} must be one class")

    def test_no_element_sets_its_own_look(self):
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                for element in ET.parse(drawing).getroot().iter():
                    found = LOOK_ATTRIBUTES & set(element.attrib)
                    self.assertFalse(found, f"<{element.tag.replace(SVG_NS, '')}> sets {sorted(found)}")

    def test_classes_exist_in_the_style(self):
        known = {line.split("{")[0].strip().lstrip(".") for line in style_block_of_guide() if not line.startswith("/*")}
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                for element in ET.parse(drawing).getroot().iter():
                    for name in element.get("class", "").split():
                        self.assertIn(name, known, f"class {name} is not in the style guide")

    def test_every_symbol_used_is_defined(self):
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                text = re.sub(r"<!--.*?-->", "", drawing.read_text(encoding="utf-8"), flags=re.S)
                defined = set(re.findall(r"\bid=\"([^\"]+)\"", text))
                used = set(re.findall(r"href=\"#([^\"]+)\"", text)) | set(re.findall(r"url\(#([^)]+)\)", text))
                # The style block names the marker and the pattern for every file: count only what a file draws.
                style = re.search(r"<style>(.*?)</style>", text, re.S).group(1)
                used_by_style = set(re.findall(r"url\(#([^)]+)\)", style))
                classes = set(re.findall(r"class=\"([^\"]+)\"", text))
                classes = {name for group in classes for name in group.split()}
                if "ts-dim" not in classes:
                    used_by_style.discard("ts-arrow")
                if "ts-hatch" not in classes:
                    used_by_style.discard("ts-hatch")
                used = (used - set(re.findall(r"url\(#([^)]+)\)", style))) | used_by_style
                self.assertLessEqual(used, defined, f"not defined: {sorted(used - defined)}")

    def test_symbols_are_the_ones_of_the_reference(self):
        """A symbol in a file is the definition of symbols.md, with the same shape."""
        reference = (REFERENCES / "symbols.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```svg\n(.*?)```", reference, re.S)
        shapes = {}
        for block in blocks:
            found = re.search(r"\bid=\"([^\"]+)\"", block)
            if found and "<use" not in block:
                shapes[found.group(1)] = "".join(block.split())
        self.assertTrue(shapes, "symbols.md has no definition")
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                text = "".join(drawing.read_text(encoding="utf-8").split())
                for name in re.findall(r"\bid=\"([^\"]+)\"", drawing.read_text(encoding="utf-8")):
                    if name in shapes:
                        self.assertIn(shapes[name], text, f"#{name} differs from symbols.md")

    def test_each_drawing_starts_with_its_frame(self):
        """The first shape is the ts-paper rectangle, half a unit inside the drawing."""
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                root = ET.parse(drawing).getroot()
                width, height = int(root.get("width")), int(root.get("height"))
                self.assertEqual(root.get("viewBox"), f"0 0 {width} {height}")
                shapes = [e for e in root if e.tag.replace(SVG_NS, "") not in ("title", "desc", "style", "defs")]
                frame = shapes[0]
                self.assertEqual(frame.get("class"), "ts-paper")
                self.assertEqual((frame.get("x"), frame.get("y")), ("0.5", "0.5"))
                self.assertEqual((frame.get("width"), frame.get("height")), (str(width - 1), str(height - 1)))

    def test_no_id_outside_defs(self):
        """Two schematics on one page must not share an id. Only the title, the description and <defs> have one."""
        for drawing in SVG_FILES:
            with self.subTest(file=drawing.name):
                root = ET.parse(drawing).getroot()
                for child in root:
                    if child.tag.replace(SVG_NS, "") in ("title", "desc", "defs"):
                        continue
                    for element in child.iter():
                        self.assertIsNone(element.get("id"), f"id {element.get('id')} is outside <defs>")

    def test_dark_style_changes_only_the_colours(self):
        text = (REFERENCES / "style-guide.md").read_text(encoding="utf-8")
        light, dark = re.findall(r"```css\n(.*?)```", text, re.S)[:2]
        colour = re.compile(r"#[0-9a-f]{6}")
        light_rules = [colour.sub("#", line) for line in light.splitlines()[1:]]
        dark_rules = [colour.sub("#", line) for line in dark.splitlines()[1:]]
        self.assertEqual(light_rules, dark_rules)

    def test_template_has_every_symbol(self):
        reference = (REFERENCES / "symbols.md").read_text(encoding="utf-8")
        names = set(re.findall(r"^### (\S+)$", reference, re.M))
        template = (ASSETS / "template.svg").read_text(encoding="utf-8")
        self.assertLessEqual(names, set(re.findall(r"\bid=\"([^\"]+)\"", template)))


class Skill(unittest.TestCase):
    def setUp(self):
        self.text = (SKILL / "SKILL.md").read_text(encoding="utf-8")

    def test_header(self):
        header = re.match(r"---\n(.*?)\n---\n", self.text, re.S)
        self.assertIsNotNone(header, "SKILL.md has no header")
        fields = dict(line.split(": ", 1) for line in header.group(1).splitlines())
        self.assertEqual(set(fields), {"name", "description"})
        self.assertEqual(fields["name"], SKILL.name)
        self.assertLessEqual(len(fields["description"]), 1024)

    def test_header_is_plain_yaml(self):
        """GitHub and the agents read the header as YAML. A colon with a space after it, or a # after a space, breaks a plain value."""
        header = re.match(r"---\n(.*?)\n---\n", self.text, re.S)
        for line in header.group(1).splitlines():
            value = line.split(": ", 1)[1]
            self.assertNotIn(": ", value, line[:40])
            self.assertNotIn(" #", value, line[:40])
            self.assertFalse(value.endswith(":"), line[:40])
            self.assertRegex(value[0], r"[A-Za-z]", line[:40])

    def test_it_is_short(self):
        self.assertLessEqual(len(self.text.splitlines()), 170)

    def test_links_and_paths_exist(self):
        files = [SKILL / "SKILL.md"] + sorted(REFERENCES.glob("*.md"))
        for file in files:
            text = file.read_text(encoding="utf-8")
            # An address inside a block of code is an example, not a link.
            text = re.sub(r"```.*?```", "", text, flags=re.S)
            for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", text):
                if target.startswith("http"):
                    continue
                with self.subTest(file=file.name, link=target):
                    self.assertTrue((file.parent / target).exists(), f"{target} does not exist")
            for target in re.findall(r"`(assets/[\w.-]+)`", text):
                with self.subTest(file=file.name, path=target):
                    self.assertTrue(list(SKILL.glob(target + "*")), f"{target} does not exist")

    def test_each_type_has_its_reference_and_its_example(self):
        types = sorted(REFERENCES.glob("type-*.md"))
        self.assertTrue(types)
        for reference in types:
            name = reference.stem.removeprefix("type-")
            with self.subTest(type=name):
                self.assertIn(f"references/{reference.name}", self.text)
                self.assertTrue(list(ASSETS.glob(f"example-{name}-*.svg")), f"no example for {name}")

    def test_each_example_has_its_type(self):
        for example in ASSETS.glob("example-*.svg"):
            name = example.stem.split("-")[1]
            with self.subTest(example=example.name):
                self.assertTrue((REFERENCES / f"type-{name}.md").exists(), f"no reference for the type {name}")
                self.assertIn(f"`assets/{example.stem}`", self.text, "the example is not in the table of SKILL.md")
                reference = (REFERENCES / f"type-{name}.md").read_text(encoding="utf-8")
                self.assertIn(f"`assets/{example.name}`", reference, "the reference does not name its example")

    def test_each_reference_has_the_same_sections(self):
        for reference in sorted(REFERENCES.glob("type-*.md")):
            text = reference.read_text(encoding="utf-8")
            with self.subTest(type=reference.name):
                parts = ("**Best for:**", "**Not for:**", "## Grid", "## How to draw each thing",
                         "## Rules that keep it true", "## Order of the drawing", "## Anti-patterns",
                         "## Check list", "## Example")
                places = [text.find(part) for part in parts]
                self.assertNotIn(-1, places, "a section is missing")
                self.assertEqual(places, sorted(places), "the sections are not in the usual order")

    def test_each_example_says_its_grid(self):
        """The first comment of a drawing gives its grid or its scale. The rules of the skill refer to it."""
        for example in sorted(ASSETS.glob("example-*.svg")):
            with self.subTest(example=example.name):
                self.assertIn("<!-- GRID:", example.read_text(encoding="utf-8"))

    def test_license_is_in_the_skill(self):
        self.assertEqual((SKILL / "LICENSE.txt").read_bytes(), (ROOT / "LICENSE").read_bytes())


if __name__ == "__main__":
    unittest.main()
