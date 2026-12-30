#!/usr/bin/env python3
"""Tools for the tech-schematics skill. Python 3.8 or later, standard library only, no network.

    python3 ts.py new TYPE NAME        copy the example of a type to NAME.svg
    python3 ts.py check FILE           find the faults that a reader would see, with the fix for each one
    python3 ts.py fix FILE             repair the style block, the missing symbols, the size and the frame
    python3 ts.py see FILE             show the drawing as text, and what each arrow links
    python3 ts.py view FILE            make a PNG image, if the machine has a browser

    python3 ts.py width "TEXT"         how wide a text is, and how wide its box must be
    python3 ts.py curve FORMULA ...    the path of a curve, from its formula
    python3 ts.py points "X,Y ..." ... measured values as a line, dots or bars
    python3 ts.py key ...              the key, centred under the drawing
    python3 ts.py move FILE ...        move a part of the drawing without typing it again
    python3 ts.py frame FILE           fit the frame to the drawing and centre it
    python3 ts.py dark FILE            make the dark version
    python3 ts.py types                list the types

Add -h after a command for its options, for example: python3 ts.py curve -h
"""

import argparse
import math
import shutil
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True      # the folder of the skill stays as it is
sys.path.insert(0, str(Path(__file__).resolve().parent))
ME = "python3 %s" % Path(__file__).resolve()

from tslib import calc, check, edit, metrics, see, skill, svgdoc, view  # noqa: E402
from tslib.svgdoc import short  # noqa: E402


def fail(message):
    print("ERROR  " + message)
    return 2


def read(path):
    path = Path(path)
    if not path.exists():
        raise SystemExit(fail("there is no file %s" % path))
    return path.read_bytes()


def parsed(path):
    """The drawing of a file, or stop with the place of the fault."""
    source = read(path)
    try:
        return source, svgdoc.Drawing(source)
    except svgdoc.ParseError as error:
        raise SystemExit(fail("%s is not well formed, line %d, column %d: %s. Repair this line first."
                              % (path, error.line, error.column, error)))


# ---------------------------------------------------------------------------------------------------------------

def cmd_types(args):
    found = skill.examples()
    words = [w.lower() for w in args.words]
    rows = []
    for kind, paths in found.items():
        text = skill.best_for(kind)
        score = sum(1 for w in words if w in (kind + " " + text).lower())
        rows.append((-score, kind, text))
    rows.sort()
    if words and rows and rows[0][0] < 0:
        rows = [r for r in rows if r[0] < 0]
    for _, kind, text in rows:
        print("%-14s %s" % (kind, text))
    print("\nStart one with: %s new TYPE NAME" % ME)
    return 0


def cmd_new(args):
    found = skill.examples()
    name = args.type.lower()
    if name in ("blank", "template"):
        source, reference = skill.ASSETS / "template.svg", "references/style-guide.md and references/symbols.md"
    else:
        name = name.replace("example-", "").replace(".svg", "")
        kind = name.split("-")[0]
        if kind not in found:
            close = [k for k in found if k.startswith(kind[:3])]
            return fail('there is no type "%s".%s List them with: ts.py types' % (kind, " Close: " + ", ".join(close) + "." if close else ""))
        source = next((p for p in found[kind] if p.stem == "example-" + name), found[kind][0])
        reference = "references/type-%s.md" % kind
    target = Path(args.name)
    if target.suffix != ".svg":
        target = target.with_name(target.name + ".svg")
    if target.exists() and not args.force:
        return fail("%s already exists. Choose another name, or add --force." % target)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(str(source), str(target))
    print("Created %s, a copy of %s." % (target, source.name))
    print("1. Read %s in the folder of the skill, if you have not." % reference)
    lines = target.read_text(encoding="utf-8").splitlines()
    where = lambda mark: next((i + 1 for i, line in enumerate(lines) if mark in line), 0)
    print("2. Change %s. It still holds the example: replace all of it with your schematic." % target)
    print("   Line %d is <title> and line %d is <desc>: write yours." % (where("<title"), where("<desc")))
    print("   Lines %d to %d are the <style> block: do not touch them." % (where("<style"), where("</style")))
    print("   The drawing starts at line %d, after the frame. Delete what your schematic does not need,"
          % (where("ts-paper\" x=") + 1))
    print("   the key and the tints too.")
    print("3. Run: %s fix %s" % (ME, target))
    print("4. Run: %s check %s" % (ME, target))
    return 0


def cmd_width(args):
    text = args.text
    classes = [args.cls if args.cls.startswith("ts-") else "ts-" + args.cls] if args.cls else ["ts-name", "ts-text", "ts-small", "ts-code"]
    for cls in classes:
        width = metrics.width_in_class(text, cls)
        box = 20 * math.ceil((width + 20) / 20)
        print('%-9s "%s" is about %d wide. A box for it is at least %d wide.' % (cls, text, math.ceil(width), box))
    return 0


def axis(values, pixels, log, name):
    if values is None or pixels is None:
        raise calc.FormulaError("give --%s FIRST LAST and --p%s FIRST LAST: two values, and the two places where they are drawn" % (name, name))
    return calc.Axis(values[0], values[1], pixels[0], pixels[1], log)


def cmd_curve(args):
    try:
        function = calc.formula(args.formula)
        x_axis = axis(args.x, args.px, args.log, "x")
        y_axis = axis(args.y, args.py, args.logy, "y")
        path = calc.curve(function, x_axis, y_axis, args.n, args.cls if args.cls.startswith("ts-") else "ts-" + args.cls)
        if not path:
            values = []
            for index in range(101):
                try:
                    values.append(function(x_axis.value(index / 100)))
                except (ValueError, ZeroDivisionError, OverflowError):
                    pass
            gives = " On this range of x the formula gives values from %s to %s." % (
                short(float("%.3g" % min(values))), short(float("%.3g" % max(values)))) if values else ""
            return fail("the curve is never inside the y range %s to %s.%s Check the formula and --y. "
                        "An angle is in radians: for degrees write deg(atan(...)) or phase(...)."
                        % (short(args.y[0]), short(args.y[1]), gives))
        print(path)
        low, high = sorted(args.y)
        cut = []
        for index in range(201):
            value = x_axis.value(index / 200)
            try:
                inside = low - 1e-9 <= function(value) <= high + 1e-9
            except (ValueError, ZeroDivisionError, OverflowError):
                inside = False
            if not inside and (not cut or cut[-1][1] != index - 1):
                cut.append([value, index])
            elif not inside:
                cut[-1][1] = index
        if cut:
            print("WARNING  the curve leaves the range of --y (%s to %s) near x = %s: it is cut there. "
                  "If you want the whole curve, give a larger range to --y and --py."
                  % (short(low), short(high), ", ".join(short(float("%.3g" % c[0])) for c in cut[:3])))
        for value in args.at or []:
            result = function(value)
            print("<!-- at x = %s the value is %s: the point is at (%s, %s) -->"
                  % (short(value), short(round(result, 4)), short(round(x_axis.pixel(value), 1)), short(round(y_axis.pixel(result), 1))))
            print('<circle class="ts-dot" cx="%s" cy="%s" r="3"/>' % (short(round(x_axis.pixel(value), 1)), short(round(y_axis.pixel(result), 1))))
        print("<!-- for the GRID comment: %s. %s. -->" % (x_axis.says("x_pixel", "x"), y_axis.says("y_pixel", "value")))
    except calc.FormulaError as error:
        return fail(str(error))
    except (ValueError, ZeroDivisionError, OverflowError) as error:
        return fail("the formula cannot be computed (%s). Check the range of --x." % error)
    return 0


def cmd_points(args):
    try:
        pairs = []
        for token in args.values.replace(";", " ").split():
            parts = token.split(",")
            if len(parts) != 2:
                raise calc.FormulaError('write each point as X,Y with a space between two points: "1,12 2,30 3,7"')
            pairs.append((float(parts[0]), float(parts[1])))
        x_axis = axis(args.x, args.px, args.log, "x")
        y_axis = axis(args.y, args.py, args.logy, "y")
        placed = [(x_axis.pixel(x), y_axis.pixel(y)) for x, y in pairs]
    except calc.FormulaError as error:
        return fail(str(error))
    except ValueError as error:
        return fail("cannot read the points (%s)." % error)
    r = lambda v: short(round(v, 1))
    if args.shape == "line":
        print('<path class="ts-wire" d="M%s"/>' % " L".join("%s,%s" % (r(x), r(y)) for x, y in placed))
    if args.shape in ("line", "dots"):
        for (x, y), (vx, vy) in zip(placed, pairs):
            print('<circle class="ts-dot" cx="%s" cy="%s" r="3"/>   <!-- %s, %s -->' % (r(x), r(y), short(vx), short(vy)))
    elif args.shape == "bars":
        base = y_axis.pixel(args.base)
        for (x, y), (vx, vy) in zip(placed, pairs):
            top, height = min(y, base), abs(base - y)
            print('<rect class="ts-main" x="%s" y="%s" width="%s" height="%s"/>   <!-- %s, %s -->'
                  % (r(x - args.bar / 2), r(top), short(args.bar), r(height), short(vx), short(vy)))
            print('<text class="ts-small ts-mid" x="%s" y="%s">%s</text>' % (r(x), r(top - 6), short(vy)))
    elif args.shape == "list":
        for (x, y), (vx, vy) in zip(placed, pairs):
            print("%s, %s is at (%s, %s)" % (short(vx), short(vy), r(x), r(y)))
    print("<!-- for the GRID comment: %s. %s. -->" % (x_axis.says("x_pixel", "x"), y_axis.says("y_pixel", "value")))
    return 0


def cmd_key(args):
    entries = []
    for entry in args.entries:
        parts = entry.split(":", 2)
        if len(parts) != 3 or parts[0] not in ("box", "line", "arrow", "dot"):
            return fail('write each entry as KIND:CLASS:WORDS, with KIND one of box, line, arrow, dot. Example: "box:main:forward path" "line:ref:answer"')
        cls = parts[1] if parts[1].startswith("ts-") else "ts-" + parts[1]
        if cls not in skill.known_classes():
            return fail('the class "%s" does not exist. Use one of: %s' % (cls, ", ".join(sorted(skill.known_classes() - {"ts"}))))
        entries.append((parts[0], cls, parts[2]))
    lines, total = calc.key(args.width, args.y, entries)
    for line in lines:
        print("  " + line)
    if total > args.width - 40:
        print("WARNING  the key is %d wide and the drawing is %d: use fewer words, or a wider drawing." % (total, args.width))
    print("<!-- the drawing must end 50 under the line of the key: its height is %s -->" % short(args.y + 50))
    return 0


def cmd_check(args):
    worst = 0
    for name in args.files:
        path = Path(name)
        source = read(path)
        _, findings = check.check(source, path.name if path.resolve().parent == skill.ASSETS else None)
        errors = [f for f in findings if f.level == "error"]
        warnings = [f for f in findings if f.level == "warning"]
        for finding in findings:
            print(str(finding).replace("FILE", str(path)))
        if not findings:
            print("OK  %s: no fault found." % path)
        else:
            print("%s: %d error%s, %d warning%s." % (path, len(errors), "" if len(errors) == 1 else "s",
                                                    len(warnings), "" if len(warnings) == 1 else "s"))
        if not errors:
            print("The check cannot tell if the schematic is true. Look at it: %s see %s" % (ME, path))
        else:
            worst = 1
            print("Repair the errors, then run the check again.")
    return worst


def write(path, source, old):
    if source != old:
        Path(path).write_bytes(source)


def cmd_fix(args):
    source, _ = parsed(args.file)
    new, done = edit.fix(source)
    write(args.file, new, source)
    for what in done:
        print("Fixed: " + what)
    if not done:
        print("Nothing to fix by machine.")
    print("Now run: %s check %s" % (ME, args.file))
    return 0


def cmd_move(args):
    source, _ = parsed(args.file)
    first = last = None
    if args.lines:
        try:
            parts = args.lines.split("-")
            first, last = int(parts[0]), int(parts[-1])
        except ValueError:
            return fail('write --lines as FIRST-LAST, for example --lines 40-52')
    new, count = edit.move(source, args.dx, args.dy, first, last)
    if not count:
        return fail("no element starts on these lines. Give the lines where the elements to move start.")
    write(args.file, new, source)
    print("Moved %d element%s by %s in x and %s in y. A line that joins a moved part to a fixed part must be redrawn."
          % (count, "" if count == 1 else "s", short(args.dx), short(args.dy)))
    return 0


def cmd_frame(args):
    source, _ = parsed(args.file)
    new, report = edit.frame(source, args.margin)
    write(args.file, new, source)
    for line in report:
        print(line)
    return 0


def cmd_see(args):
    _, drawing = parsed(args.file)
    for line in see.report(drawing, args.zoom):
        print(line)
    return 0


def cmd_view(args):
    _, drawing = parsed(args.file)
    if args.output:
        target = Path(args.output)
    else:
        # Not beside the schematic: the user asked for an SVG file, not for an image
        target = Path(tempfile.gettempdir()) / "tech-schematics" / (Path(args.file).stem + ".png")
        target.parent.mkdir(parents=True, exist_ok=True)
    tool = view.render(args.file, target, int(math.ceil(drawing.width)), int(math.ceil(drawing.height)), args.scale)
    if tool is None:
        print("No tool on this machine can make an image (no Chrome, Chromium, Edge, rsvg-convert or Inkscape).")
        print("Look at the drawing as text instead: %s see %s" % (ME, args.file))
        return 3
    print("Wrote the image %s with %s. Open it and look at it." % (target, tool))
    return 0


def cmd_dark(args):
    source, _ = parsed(args.file)
    path = Path(args.file)
    target = path.with_name(path.stem + "-dark.svg")
    try:
        target.write_bytes(edit.dark(source))
    except ValueError as error:
        return fail(str(error))
    print("Wrote %s: the same drawing with the dark style block." % target)
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="ts.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command")

    p = commands.add_parser("types", help="list the types, or the ones that fit some words")
    p.add_argument("words", nargs="*")
    p.set_defaults(run=cmd_types)

    p = commands.add_parser("new", help="copy the example of a type")
    p.add_argument("type", help="a type (bode, block, state...), an example (tree-files), or blank")
    p.add_argument("name", help="the file to create, for example docs/filter or docs/filter.svg")
    p.add_argument("--force", action="store_true", help="replace a file that exists")
    p.set_defaults(run=cmd_new)

    p = commands.add_parser("width", help="the width of a text")
    p.add_argument("text")
    p.add_argument("--class", dest="cls", default="", help="name, text, small or code. Without it: all four")
    p.set_defaults(run=cmd_width)

    for name, text in (("curve", "the path of a formula"), ("points", "measured values as a line, dots or bars")):
        p = commands.add_parser(name, help=text, formatter_class=argparse.RawDescriptionHelpFormatter, epilog="""
An axis is two values and the two places (in pixels) where they are drawn.
Example: frequencies 10 Hz to 100 kHz drawn from x=100 to x=580, on a logarithmic axis,
and gains 0 dB at y=60 down to -40 dB at y=140:

  ts.py curve "db(1/(1+j*f/1000))" --x 10 100000 --px 100 580 --log --y 0 -40 --py 60 140 --at 1000
  ts.py points "1,12 2,30 3,7" --x 0 4 --px 100 500 --y 0 40 --py 300 60 --as bars

In a formula the variable is x (f, t and w are the same variable). Functions: sin cos tan atan exp ln log10 sqrt
abs min max, db(v) = 20*log10(|v|), phase(v) in degrees. Constants: pi, e, j.""")
        p.add_argument("formula" if name == "curve" else "values", help='for example "sin(2*pi*t)"' if name == "curve" else 'for example "1,12 2,30 3,7"')
        p.add_argument("--x", nargs=2, type=float, metavar=("FIRST", "LAST"), help="two values of x")
        p.add_argument("--px", nargs=2, type=float, metavar=("FIRST", "LAST"), help="where these two values are, in pixels")
        p.add_argument("--y", nargs=2, type=float, metavar=("FIRST", "LAST"), help="two values of y")
        p.add_argument("--py", nargs=2, type=float, metavar=("FIRST", "LAST"), help="where these two values are, in pixels")
        p.add_argument("--log", "--logx", action="store_true", help="the x axis is logarithmic")
        p.add_argument("--logy", action="store_true", help="the y axis is logarithmic")
        if name == "curve":
            p.add_argument("--at", nargs="+", type=float, metavar="X", help="values of x where you want a dot and the value")
            p.add_argument("--n", type=int, help="number of pieces (default: one for each 10 pixels)")
            p.add_argument("--class", dest="cls", default="ts-wire", help="class of the path: wire (default), ref, thin")
            p.set_defaults(run=cmd_curve)
        else:
            p.add_argument("--as", dest="shape", choices=("line", "dots", "bars", "list"), default="line")
            p.add_argument("--bar", type=float, default=40, help="width of a bar (default 40)")
            p.add_argument("--base", type=float, default=0, help="value where the bars start (default 0)")
            p.set_defaults(run=cmd_points)

    p = commands.add_parser("key", help="the key, centred", epilog='Example: ts.py key --width 720 --y 300 "box:main:forward path" "line:ref:answer"')
    p.add_argument("--width", type=float, required=True, help="width of the drawing")
    p.add_argument("--y", type=float, required=True, help="y of the light line above the key: at least 20 under the drawing")
    p.add_argument("entries", nargs="+", help="KIND:CLASS:WORDS with KIND one of box, line, arrow, dot")
    p.set_defaults(run=cmd_key)

    p = commands.add_parser("check", help="find the faults")
    p.add_argument("files", nargs="+")
    p.set_defaults(run=cmd_check)

    p = commands.add_parser("fix", help="repair what a machine can repair")
    p.add_argument("file")
    p.set_defaults(run=cmd_fix)

    p = commands.add_parser("move", help="move elements", epilog="Example: ts.py move name.svg --dx 160 --lines 40-52")
    p.add_argument("file")
    p.add_argument("--dx", type=float, default=0, help="to the right (negative: to the left)")
    p.add_argument("--dy", type=float, default=0, help="down (negative: up)")
    p.add_argument("--lines", help="FIRST-LAST: the lines of the file where the elements start. Without it: everything")
    p.set_defaults(run=cmd_move)

    p = commands.add_parser("frame", help="fit the frame to the drawing and centre it")
    p.add_argument("file")
    p.add_argument("--margin", type=float, default=20, help="free space around the drawing (default 20)")
    p.set_defaults(run=cmd_frame)

    p = commands.add_parser("see", help="show the drawing as text")
    p.add_argument("file")
    p.add_argument("--zoom", type=int, default=1, choices=(1, 2), help="2 shows twice the detail")
    p.set_defaults(run=cmd_see)

    p = commands.add_parser("view", help="make a PNG image")
    p.add_argument("file")
    p.add_argument("-o", "--output", help="the image to write (default: in the temporary folder of the machine)")
    p.add_argument("--scale", type=int, default=2)
    p.set_defaults(run=cmd_view)

    p = commands.add_parser("dark", help="make the dark version, name-dark.svg")
    p.add_argument("file")
    p.set_defaults(run=cmd_dark)

    argv = list(sys.argv[1:] if argv is None else argv)
    # A formula or a list of points can start with a minus sign: it is not an option
    if len(argv) > 1 and argv[0] in ("curve", "points", "width") and argv[1].startswith("-") and \
            not argv[1].startswith("--") and argv[1] not in ("-h",):
        argv[1] = " " + argv[1]
    args = parser.parse_args(argv)
    if not getattr(args, "run", None):
        print(__doc__)
        return 0
    return args.run(args)


if __name__ == "__main__":
    sys.exit(main())
