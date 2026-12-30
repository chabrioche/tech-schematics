"""Computes what an agent should not compute in its head: the points of a curve, a scale, a key, a width."""

import ast
import cmath
import math

from . import metrics
from .svgdoc import short


def _db(value):
    return 20 * math.log10(abs(value))


def _phase(value):
    return math.degrees(cmath.phase(value))


FUNCTIONS = {
    "sin": math.sin, "cos": math.cos, "tan": math.tan, "asin": math.asin, "acos": math.acos, "atan": math.atan,
    "atan2": math.atan2, "sinh": math.sinh, "cosh": math.cosh, "tanh": math.tanh, "exp": math.exp,
    "ln": math.log, "log": math.log, "log10": math.log10, "log2": math.log2, "sqrt": math.sqrt, "abs": abs,
    "min": min, "max": max, "floor": math.floor, "ceil": math.ceil, "round": round, "deg": math.degrees,
    "rad": math.radians, "db": _db, "phase": _phase, "sign": lambda v: (v > 0) - (v < 0),
}
CONSTANTS = {"pi": math.pi, "e": math.e, "j": 1j}
ALLOWED = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Call, ast.Name, ast.Constant, ast.Load, ast.Add, ast.Sub,
           ast.Mult, ast.Div, ast.Pow, ast.Mod, ast.USub, ast.UAdd, ast.IfExp, ast.Compare, ast.Lt, ast.LtE, ast.Gt,
           ast.GtE, ast.Eq, ast.NotEq, ast.BoolOp, ast.And, ast.Or)
VARIABLES = ("x", "f", "t", "w")


class FormulaError(Exception):
    pass


def formula(text):
    """A function of one variable from a formula such as '1/sqrt(1+(f/1000)**2)'. Only arithmetic is allowed."""
    try:
        tree = ast.parse(text.strip().replace("^", "**"), mode="eval")
    except SyntaxError:
        raise FormulaError("cannot read the formula %r. Write it as in Python: 2*x**2 + 1, sin(2*pi*t), db(1/(1+j*f/1000))" % text)
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            raise FormulaError("the formula can only hold numbers, x, + - * / ** and the functions: " + ", ".join(sorted(FUNCTIONS)))
        if isinstance(node, ast.Name) and node.id not in FUNCTIONS and node.id not in CONSTANTS and node.id not in VARIABLES:
            raise FormulaError("unknown name %r. The variable is x (or f, t, w). Functions: %s. Constants: pi, e, j."
                               % (node.id, ", ".join(sorted(FUNCTIONS))))
        if isinstance(node, ast.Call) and not (isinstance(node.func, ast.Name) and node.func.id in FUNCTIONS):
            raise FormulaError("only these functions exist: " + ", ".join(sorted(FUNCTIONS)))
    code = compile(tree, "<formula>", "eval")

    def function(value):
        names = dict(FUNCTIONS)
        names.update(CONSTANTS)
        names.update({name: value for name in VARIABLES})
        result = eval(code, {"__builtins__": {}}, names)
        if isinstance(result, complex):
            if abs(result.imag) > 1e-9 * max(1.0, abs(result.real)):
                raise FormulaError("the formula gives a complex number: wrap it in abs(...), db(...) or phase(...)")
            result = result.real
        return float(result)

    return function


class Axis:
    """Maps a value to a place in the drawing: the value v0 is at the pixel p0, and v1 at p1."""

    def __init__(self, v0, v1, p0, p1, log=False):
        if v0 == v1:
            raise FormulaError("the two ends of an axis must have different values")
        if log and (v0 <= 0 or v1 <= 0):
            raise FormulaError("a logarithmic axis cannot start at 0 or below")
        self.v0, self.v1, self.p0, self.p1, self.log = v0, v1, p0, p1, log

    def pixel(self, value):
        if self.log:
            return self.p0 + (self.p1 - self.p0) * math.log10(value / self.v0) / math.log10(self.v1 / self.v0)
        return self.p0 + (self.p1 - self.p0) * (value - self.v0) / (self.v1 - self.v0)

    def value(self, share):
        if self.log:
            return self.v0 * (self.v1 / self.v0) ** share
        return self.v0 + (self.v1 - self.v0) * share

    def says(self, pixel_name, value_name):
        if self.log:
            decade = (self.p1 - self.p0) / math.log10(self.v1 / self.v0)
            return "%s = %s %s %s * log10(%s / %s)" % (pixel_name, short(self.p0), "+" if decade >= 0 else "-", short(abs(decade)), value_name, short(self.v0))
        unit = (self.p1 - self.p0) / (self.v1 - self.v0)
        origin = self.p0 - unit * self.v0
        return "%s = %s %s %s * %s" % (pixel_name, short(origin), "+" if unit >= 0 else "-", short(abs(unit)), value_name)


def curve(function, x_axis, y_axis, count=None, cls="ts-wire"):
    """The <path> of a formula. The curve is cut where it leaves the frame of the y axis."""
    if count is None:
        count = max(24, int(abs(x_axis.p1 - x_axis.p0) / 10))
    low, high = sorted((y_axis.p0, y_axis.p1))
    pieces, current = [], []
    previous = None
    for index in range(count + 1):
        value = x_axis.value(index / count)
        try:
            y = y_axis.pixel(function(value))
            if math.isnan(y) or math.isinf(y):
                raise ValueError
        except (ValueError, ZeroDivisionError, OverflowError):
            y = None
        x = x_axis.pixel(value)
        if y is None:
            if current:
                pieces.append(current)
            current, previous = [], None
            continue
        inside = low - 1e-9 <= y <= high + 1e-9
        if previous is not None and inside != previous[2]:
            limit = low if (y < low or previous[1] < low) else high
            t = (limit - previous[1]) / (y - previous[1]) if y != previous[1] else 0
            edge = (previous[0] + t * (x - previous[0]), limit)
            if inside:
                current = [edge]
            else:
                current.append(edge)
                pieces.append(current)
                current = []
        if inside:
            current.append((x, y))
        previous = (x, y, inside)
    if current:
        pieces.append(current)
    texts = []
    for piece in pieces:
        points = []
        for x, y in piece:
            point = "%s,%s" % (short(round(x, 1)), short(round(y, 1)))
            if not points or points[-1] != point:
                points.append(point)
        if len(points) > 1:
            texts.append("M" + " L".join(points))
    d = " ".join(texts)
    return '<path class="%s" d="%s"/>' % (cls, d) if d else ""


def key(width, y, entries):
    """The lines of a key under a light line at y. An entry is (kind, class, words): kind is box, line, arrow, dot."""
    sizes = [38 + metrics.width_in_class(words, "ts-text") for _, _, words in entries]
    total = sum(sizes) + 28 * (len(entries) - 1)
    x = (width - total) / 2
    out = ['<!-- KEY: one sample and one to four words for each tint, line style or symbol that has a meaning -->',
           '<path class="ts-light" d="M20,%s H%s"/>' % (short(y), short(width - 20))]
    for (kind, cls, words), size in zip(entries, sizes):
        left = round(x)
        if kind == "box":
            out.append('<rect class="%s" x="%d" y="%s" width="30" height="16"/>' % (cls, left, short(y + 17)))
        elif kind == "dot":
            out.append('<circle class="%s" cx="%d" cy="%s" r="7"/>' % (cls, left + 15, short(y + 25)))
        elif kind == "arrow":
            extra = "" if cls in ("ts-flow", "ts-dim") else ' marker-end="url(#ts-arrow)"'
            out.append('<path class="%s" d="M%d,%s H%d"%s/>' % (cls, left, short(y + 25), left + 30, extra))
        else:
            out.append('<path class="%s" d="M%d,%s H%d"/>' % (cls, left, short(y + 25), left + 30))
        out.append('<text class="ts-text" x="%d" y="%s">%s</text>' % (left + 38, short(y + 30), escape(words)))
        x += size + 28
    return out, total


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
