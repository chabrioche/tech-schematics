"""Checks of the tool of the skill, scripts/ts.py. Standard library only.

Run from the root of the repository:

    python3 -m unittest discover -s tests -v
"""

import ast
import contextlib
import io
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "tech-schematics"
SCRIPTS = SKILL / "scripts"
ASSETS = SKILL / "assets"

sys.dont_write_bytecode = True
sys.path.insert(0, str(SCRIPTS))

import ts  # noqa: E402
from tslib import calc, check, edit, metrics, see, skill, svgdoc  # noqa: E402

BLOCK = (ASSETS / "example-block-pll.svg").read_text(encoding="utf-8")
BODE = (ASSETS / "example-bode-low-pass.svg").read_text(encoding="utf-8")


# A schematic of a user: the block diagram with its own title and its own names
USER = BLOCK.replace('<title id="ts-title">', '<title id="ts-title">My ', 1)
for _old, _new in (("Detector", "Mixer"), ("of phase", "of signals"), ("Filter", "Amplifier"), ("low-pass", "of gain"),
                   ("VCO", "ADC"), ("oscillator", "converter"), ("Divider", "Monitor"), ("forward path", "signal path"),
                   ("feedback path", "control path")):
    USER = USER.replace(">%s<" % _old, ">%s<" % _new)


def codes(text, level="error", example=False):
    """The codes of the faults that the check finds in a schematic. Most tests change one thing in an example,
    so the fault "this is still the example" is counted only when a test asks for it."""
    _, findings = check.check(text.encode("utf-8"))
    return {f.code for f in findings if f.level == level and (example or f.code != "example")}


def own(text):
    """An example with another title."""
    return text.replace("<title id=\"ts-title\">", "<title id=\"ts-title\">My ", 1)


def run(*arguments):
    """Run ts.py with arguments. Returns (exit code, what it printed)."""
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        try:
            code = ts.main([str(a) for a in arguments])
        except SystemExit as stop:
            code = stop.code
    return code, output.getvalue()


class Check(unittest.TestCase):
    def test_every_example_passes(self):
        for drawing in sorted(ASSETS.glob("*.svg")):
            with self.subTest(file=drawing.name):
                _, findings = check.check(drawing.read_bytes(), drawing.name)
                self.assertEqual([str(f) for f in findings], [])

    def test_a_copy_of_an_example_must_change_its_title(self):
        self.assertEqual(codes(BLOCK), {"title"})
        self.assertEqual(codes(own(BLOCK)), set())

    def test_it_finds_each_fault(self):
        faults = {
            "xml": BLOCK.replace("</svg>", ""),
            "style": BLOCK.replace("stroke-width: 1.5; stroke-linecap", "stroke-width: 3; stroke-linecap"),
            "symbol": re.sub(r"<marker.*?</marker>", "", BLOCK, flags=re.S),
            "look": BLOCK.replace('<rect class="ts-tool" x="300"', '<rect fill="red" class="ts-tool" x="300"'),
            "class": BLOCK.replace('class="ts-tool" x="300"', 'class="ts-box" x="300"'),
            "overflow": BLOCK.replace(">Detector<", ">Phase and frequency detector<"),
            "arrow": BLOCK.replace('d="M260,100 H300"', 'd="M260,100 H290"'),
            "on-line": BLOCK.replace('x="250" y="210"', 'x="250" y="224"'),
            "overlap": BLOCK.replace('x="200" y="115">of phase', 'x="200" y="100">of phase'),
            "outside": BLOCK.replace('x="664" y="90"', 'x="714" y="90"'),
            "frame": BLOCK.replace('width="719" height="349"', 'width="639" height="349"'),
            "size": BLOCK.replace('width="720" height="350" role', 'width="640" height="350" role'),
            "loads": BLOCK.replace("</svg>", "<script>1</script></svg>"),
            "id": BLOCK.replace('<rect class="ts-tool" x="300"', '<rect id="divider" class="ts-tool" x="300"'),
        }
        for code, text in faults.items():
            with self.subTest(fault=code):
                self.assertNotEqual(text, BLOCK, "the test did not change the example")
                self.assertIn(code, codes(own(text)))

    def test_a_schematic_that_is_still_the_example_is_a_fault(self):
        self.assertEqual(codes(own(BLOCK), example=True), {"example"})
        self.assertEqual(codes(USER, example=True), set())

    def test_an_arrow_must_not_end_inside_a_box(self):
        self.assertIn("arrow", codes(own(BLOCK.replace('d="M640,100 V220 H420"', 'd="M640,100 V220 H400"'))))

    def test_a_fault_says_its_line_and_its_fix(self):
        text = own(BLOCK.replace(">Detector<", ">Phase and frequency detector<"))
        _, findings = check.check(text.encode("utf-8"))
        fault = next(f for f in findings if f.code == "overflow")
        self.assertIn("Phase and frequency detector", text.splitlines()[fault.line - 1])
        self.assertIn("at least", fault.fix)

    def test_a_colour_of_main_and_the_dark_style_are_allowed(self):
        self.assertEqual(codes(own(BLOCK.replace("fill: #d6d6d6", "fill: #c9daf2"))), set())
        self.assertEqual(codes(edit.dark(own(BLOCK).encode("utf-8")).decode("utf-8")), set())


class Width(unittest.TestCase):
    def test_widths_are_the_ones_of_helvetica(self):
        # Measured in a browser with a font that has the widths of Helvetica
        for text, cls, measured in (("forward path", "ts-text", 78.6), ("Detector", "ts-name", 67.6),
                                    ("low-pass", "ts-small", 46.7), ("main()", "ts-code", 46.8)):
            with self.subTest(text=text):
                self.assertAlmostEqual(metrics.width_in_class(text, cls), measured, delta=0.05 * measured)

    def test_a_quantity_with_an_index_is_measured(self):
        drawing = svgdoc.Drawing(BLOCK.encode("utf-8"))
        text = next(t for t in drawing.texts if t.string == "fref")
        self.assertTrue(12 < text.width < 22, text.width)


class Repair(unittest.TestCase):
    def test_fix_repairs_the_style_the_symbols_and_the_frame(self):
        text = own(BLOCK)
        text = text.replace("stroke-width: 1.5; stroke-linecap", "stroke-width: 3; stroke-linecap")
        text = re.sub(r"\s*<!-- Arrow head.*?</marker>", "", text, flags=re.S)
        text = text.replace('width="719" height="349"', 'width="600" height="300"')
        text = text.replace("<!-- JUNCTIONS", '<use href="#resistor" x="40" y="40"/>\n  <!-- JUNCTIONS')
        self.assertEqual(codes(text), {"style", "symbol", "frame"})
        fixed, done = edit.fix(text.encode("utf-8"))
        self.assertEqual(codes(fixed.decode("utf-8")), set())
        self.assertEqual(len(done), 3)

    def test_fix_keeps_a_colour(self):
        text = own(BLOCK).replace("fill: #d6d6d6", "fill: #c9daf2").replace("stroke-width: 1.5; stroke-linecap", "stroke-width: 3; stroke-linecap")
        fixed, _ = edit.fix(text.encode("utf-8"))
        self.assertIn("fill: #c9daf2", fixed.decode("utf-8"))
        self.assertEqual(codes(fixed.decode("utf-8")), set())

    def test_fix_changes_nothing_in_an_example(self):
        for drawing in sorted(ASSETS.glob("*.svg")):
            with self.subTest(file=drawing.name):
                source = drawing.read_bytes()
                self.assertEqual(edit.fix(source), (source, []))

    def test_move_shifts_every_kind_of_element(self):
        moved, count = edit.move(BLOCK.encode("utf-8"), 40, 20)
        text = moved.decode("utf-8")
        self.assertGreater(count, 20)
        self.assertIn('d="M80,120 H180"', text)                                # a path
        self.assertIn('<rect class="ts-main" x="180" y="90" width="120" height="60"/>', text)
        self.assertIn('<use href="#junction" x="680" y="120"/>', text)
        self.assertIn('x="240" y="118">Detector', text)
        self.assertIn('<rect class="ts-paper" x="0.5" y="0.5"', text)          # the frame stays

    def test_move_can_take_some_lines_only(self):
        lines = BLOCK.splitlines()
        line = next(i + 1 for i, text in enumerate(lines) if ">Detector<" in text)
        moved, count = edit.move(BLOCK.encode("utf-8"), 20, 0, line, line)
        self.assertEqual(count, 1)
        changed = [i for i, (a, b) in enumerate(zip(lines, moved.decode("utf-8").splitlines())) if a != b]
        self.assertEqual(changed, [line - 1])

    def test_a_path_keeps_its_relative_parts_when_it_moves(self):
        self.assertEqual(edit.shift_path("M0,0 H20 a5,5 0 0 1 10,0 V30 l5,5 Z", 100, 50), "M100,50 H120 a5,5 0 0 1 10,0 V80 l5,5 Z")

    def test_frame_fits_a_drawing_that_grew(self):
        text = own(BLOCK).replace('d="M580,100 H690"', 'd="M580,100 H790"').replace('x="664" y="90"', 'x="764" y="90"')
        self.assertIn("outside", codes(text))
        framed, _ = edit.frame(text.encode("utf-8"))
        framed = framed.decode("utf-8")
        self.assertEqual(codes(framed), set())
        drawing = svgdoc.Drawing(framed.encode("utf-8"))
        self.assertGreaterEqual(drawing.width, 810)
        key = check.key_line(drawing)
        self.assertEqual(key[0].node.attrs["d"], "M20,%d H%d" % (key[1], drawing.width - 20))

    def test_frame_leaves_every_example_without_fault(self):
        for drawing in sorted(ASSETS.glob("example-*.svg")):
            with self.subTest(file=drawing.name):
                framed, _ = edit.frame(own(drawing.read_text(encoding="utf-8")).encode("utf-8"))
                self.assertEqual(codes(framed.decode("utf-8")), set())

    def test_dark_changes_only_the_style(self):
        dark = edit.dark(BLOCK.encode("utf-8")).decode("utf-8")
        self.assertEqual(skill.style_lines(re.search(r"<style>(.*?)</style>", dark, re.S).group(1)), skill.dark_style())
        self.assertEqual(dark.split("</style>")[1], BLOCK.split("</style>")[1])


class Compute(unittest.TestCase):
    def test_curve_gives_the_curves_of_the_bode_example(self):
        x = calc.Axis(10, 100000, 100, 580, log=True)
        gain = calc.curve(calc.formula("db(1/(1+j*f/1000))"), x, calc.Axis(0, -50, 60, 160))
        phase = calc.curve(calc.formula("phase(1/(1+j*f/1000))"), x, calc.Axis(0, -90, 220, 310))
        self.assertIn(gain.replace('class="ts-wire" ', ""), BODE.replace('class="ts-wire" ', ""))
        self.assertIn(phase.replace('class="ts-wire" ', ""), BODE.replace('class="ts-wire" ', ""))

    def test_a_curve_is_cut_at_the_frame(self):
        path = calc.curve(calc.formula("1/x"), calc.Axis(-2, 2, 100, 500), calc.Axis(-5, 5, 300, 100))
        ys = [float(pair.split(",")[1]) for pair in re.findall(r"[-\d.]+,[-\d.]+", path)]
        self.assertEqual((min(ys), max(ys)), (100, 300))
        self.assertEqual(path.count("M"), 2)

    def test_a_formula_is_only_arithmetic(self):
        self.assertAlmostEqual(calc.formula("2*x^2 + sin(pi/2)")(3), 19)
        for text in ("__import__('os').system('true')", "x.real", "open('f')", "[x for x in (1,)]", "lambda: 1", "y + 1"):
            with self.subTest(formula=text):
                with self.assertRaises(calc.FormulaError):
                    calc.formula(text)

    def test_an_axis_says_its_scale(self):
        self.assertEqual(calc.Axis(10, 100000, 100, 580, log=True).says("x_pixel", "f"), "x_pixel = 100 + 120 * log10(f / 10)")
        self.assertEqual(calc.Axis(0, -40, 60, 140).says("y_pixel", "gain"), "y_pixel = 60 - 2 * gain")

    def test_key_is_centred_and_passes_the_check(self):
        lines, total = calc.key(720, 300, [("box", "ts-main", "forward path"), ("line", "ts-ref", "answer")])
        text = own(BLOCK)
        text = text[:text.index("  <!-- KEY")] + "\n".join("  " + line for line in lines) + "\n</svg>\n"
        self.assertEqual(codes(text), set())
        drawing = svgdoc.Drawing(text.encode("utf-8"))
        items = [i for i in drawing.items if i.bbox[1] > 300]
        left, right = min(i.bbox[0] for i in items), 720 - max(i.bbox[2] for i in items)
        self.assertAlmostEqual(left, right, delta=2)


class See(unittest.TestCase):
    def test_it_says_what_each_arrow_links(self):
        text = "\n".join(see.report(svgdoc.Drawing(BLOCK.encode("utf-8"))))
        for line in ('from "Detector" to "Filter"', 'from "Filter" to "VCO"', 'from "Divider" to "Detector"'):
            self.assertIn(line, text)
        self.assertIn('"Divider", light gray, x=300 to 420, y=190 to 250', text)

    def test_the_picture_shows_the_texts_at_their_place(self):
        lines = see.picture(svgdoc.Drawing(BLOCK.encode("utf-8")))
        row = next(line for line in lines if "Detector" in line)
        self.assertLess(row.index("Detector"), row.index("Filter"))
        self.assertLess(row.index("Filter"), row.index("VCO"))
        self.assertTrue(all(len(line) <= 6 + 720 / 8 + 8 for line in lines))

    def test_every_example_can_be_shown(self):
        for drawing in sorted(ASSETS.glob("*.svg")):
            with self.subTest(file=drawing.name):
                self.assertTrue(see.report(svgdoc.Drawing(drawing.read_bytes())))


class CommandLine(unittest.TestCase):
    def test_new_copies_the_example_of_each_type(self):
        with tempfile.TemporaryDirectory() as folder:
            for kind in skill.examples():
                code, output = run("new", kind, Path(folder) / kind)
                self.assertEqual(code, 0, output)
                self.assertTrue((Path(folder) / (kind + ".svg")).exists())
            code, output = run("new", "block", Path(folder) / "block")
            self.assertEqual(code, 2)
            self.assertIn("already exists", output)
            code, output = run("new", "blok", Path(folder) / "other")
            self.assertEqual(code, 2)
            self.assertIn("block", output)
            code, _ = run("new", "blank", Path(folder) / "empty.svg")
            self.assertEqual((Path(folder) / "empty.svg").read_bytes(), (ASSETS / "template.svg").read_bytes())

    def test_check_gives_1_when_there_is_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "loop.svg"
            path.write_text(USER, encoding="utf-8")
            self.assertEqual(run("check", path)[0], 0)
            path.write_text(USER.replace(">Mixer<", ">Phase and frequency detector<"), encoding="utf-8")
            code, output = run("check", path)
            self.assertEqual(code, 1)
            self.assertIn("[overflow]", output)
            path.write_text("<svg", encoding="utf-8")
            self.assertEqual(run("check", path)[0], 1)
            self.assertEqual(run("see", path)[0], 2)
            self.assertEqual(run("check", Path(folder) / "none.svg")[0], 2)

    def test_the_other_commands_run(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "loop.svg"
            path.write_text(own(BLOCK), encoding="utf-8")
            for arguments in (("fix", path), ("see", path), ("see", path, "--zoom", "2"), ("frame", path),
                              ("move", path, "--dx", "20", "--lines", "54-56"), ("dark", path), ("types",),
                              ("types", "frequency"), ("width", "Loop filter"), ("width", "Loop filter", "--class", "name"),
                              ("key", "--width", "720", "--y", "300", "box:main:forward path", "arrow:ref:answer"),
                              ("curve", "sin(2*pi*t)", "--x", "0", "2", "--px", "100", "500", "--y", "-1", "1", "--py", "200", "100", "--at", "0.25"),
                              ("points", "1,12 2,30 3,7", "--x", "0", "4", "--px", "100", "500", "--y", "0", "40", "--py", "300", "60", "--as", "bars")):
                with self.subTest(command=arguments[0]):
                    code, output = run(*arguments)
                    self.assertEqual(code, 0, output)
                    self.assertTrue(output.strip())
            self.assertTrue((Path(folder) / "loop-dark.svg").exists())

    def test_a_wrong_use_says_what_to_write(self):
        code, output = run("curve", "-atan(200/f)", "--x", "1", "1000", "--px", "0", "100", "--y", "-2", "0", "--py", "0", "100")
        self.assertEqual(code, 0, output)
        code, output = run("curve", "atan(200/f)", "--x", "1", "1000", "--px", "0", "100", "--y", "-90", "-10", "--py", "0", "100")
        self.assertIn("radians", output)
        for arguments, word in ((("curve", "foo(x)", "--x", "0", "1", "--px", "0", "1", "--y", "0", "1", "--py", "0", "1"), "functions"),
                                (("curve", "x"), "--x FIRST LAST"),
                                (("key", "--width", "720", "--y", "300", "forward path"), "KIND:CLASS:WORDS"),
                                (("points", "1 2 3", "--x", "0", "4", "--px", "0", "1", "--y", "0", "1", "--py", "0", "1"), "X,Y")):
            with self.subTest(command=arguments):
                code, output = run(*arguments)
                self.assertEqual(code, 2)
                self.assertIn(word, output)

    def test_curve_warns_when_the_curve_is_cut(self):
        _, output = run("curve", "db(j*f/200/(1+j*f/200))", "--x", "1", "100000", "--px", "100", "700", "--log", "--y", "0", "-40", "--py", "60", "140")
        self.assertIn("WARNING", output)


class Scripts(unittest.TestCase):
    def test_they_use_the_standard_library_only(self):
        for script in sorted(SCRIPTS.rglob("*.py")):
            with self.subTest(file=script.name):
                for node in ast.walk(ast.parse(script.read_text(encoding="utf-8"))):
                    names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                        [node.module] if isinstance(node, ast.ImportFrom) and node.level == 0 else []
                    for name in names:
                        self.assertIn(name.split(".")[0], set(sys.stdlib_module_names) | {"tslib"})

    def test_they_do_not_reach_the_network(self):
        for script in sorted(SCRIPTS.rglob("*.py")):
            with self.subTest(file=script.name):
                text = script.read_text(encoding="utf-8")
                for word in ("urllib", "http.client", "socket", "requests"):
                    self.assertNotIn(word, text)

    def test_they_leave_no_file_in_the_skill(self):
        self.assertEqual([p.name for p in SCRIPTS.rglob("*") if p.is_file() and p.suffix != ".py"], [])

    def test_skill_names_only_commands_that_exist(self):
        text = (SKILL / "SKILL.md").read_text(encoding="utf-8") + (SKILL / "references" / "by-hand.md").read_text(encoding="utf-8")
        commands = set(re.findall(r"^\s+python3 ts\.py (\w+)", ts.__doc__, re.M))
        used = set(re.findall(r"`ts\.py (\w+)", text)) | set(re.findall(r"^\| [^|]+ \| `(\w+) ", text, re.M))
        self.assertTrue(used)
        self.assertLessEqual(used, commands)
        self.assertGreaterEqual(used, {"new", "fix", "check", "see"})


if __name__ == "__main__":
    unittest.main()
