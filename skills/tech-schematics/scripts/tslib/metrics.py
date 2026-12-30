"""The width of a text, from the widths of its letters. No font file is needed.

The widths are the ones of Helvetica, in thousandths of the font size. Arial and Liberation Sans have the same.
"""

REGULAR = {
    " ": 278, "!": 278, '"': 355, "#": 556, "$": 556, "%": 889, "&": 667, "'": 191, "(": 333, ")": 333, "*": 389,
    "+": 584, ",": 278, "-": 333, ".": 278, "/": 278, ":": 278, ";": 278, "<": 584, "=": 584, ">": 584, "?": 556,
    "@": 1015, "A": 667, "B": 667, "C": 722, "D": 722, "E": 667, "F": 611, "G": 778, "H": 722, "I": 278, "J": 500,
    "K": 667, "L": 556, "M": 833, "N": 722, "O": 778, "P": 667, "Q": 778, "R": 722, "S": 667, "T": 611, "U": 722,
    "V": 667, "W": 944, "X": 667, "Y": 667, "Z": 611, "[": 278, "\\": 278, "]": 278, "^": 469, "_": 556, "`": 333,
    "a": 556, "b": 556, "c": 500, "d": 556, "e": 556, "f": 278, "g": 556, "h": 556, "i": 222, "j": 222, "k": 500,
    "l": 222, "m": 833, "n": 556, "o": 556, "p": 556, "q": 556, "r": 333, "s": 500, "t": 278, "u": 556, "v": 500,
    "w": 722, "x": 500, "y": 500, "z": 500, "{": 334, "|": 260, "}": 334, "~": 584,
    "\u2212": 584, "\u00b1": 549, "\u00d7": 584, "\u00f7": 549, "\u00b0": 400, "\u00b5": 576, "\u03a9": 768,
    "\u2264": 549, "\u2265": 549, "\u2192": 1000, "\u2190": 1000, "\u2026": 1000, "\u00bd": 834, "\u2013": 556,
    "\u2014": 1000, "\u00b7": 278, "\u03c0": 549, "\u0394": 612, "\u2248": 549, "\u2260": 549, "\u221e": 713, "\u00b2": 333, "\u00b3": 333, "\u2032": 247, "\u2033": 411,
}
BOLD = dict(REGULAR)
BOLD.update({
    "!": 333, '"': 474, "&": 722, "'": 238, ":": 333, ";": 333, "?": 611, "@": 975, "A": 722, "B": 722, "J": 556,
    "K": 722, "L": 611, "^": 584, "a": 556, "b": 611, "c": 556, "d": 611, "f": 333, "g": 611, "h": 611, "i": 278,
    "j": 278, "k": 556, "l": 278, "m": 889, "n": 611, "o": 611, "p": 611, "q": 611, "r": 389, "s": 556, "t": 333,
    "u": 611, "v": 556, "w": 778, "x": 556, "y": 556, "{": 389, "|": 280, "}": 389,
})
# Times italic, for a quantity (ts-var)
ITALIC = {
    " ": 250, "A": 611, "B": 611, "C": 667, "D": 722, "E": 611, "F": 611, "G": 722, "H": 722, "I": 333, "J": 444,
    "K": 667, "L": 556, "M": 833, "N": 667, "O": 722, "P": 611, "Q": 722, "R": 611, "S": 500, "T": 556, "U": 722,
    "V": 611, "W": 833, "X": 611, "Y": 556, "Z": 556, "a": 500, "b": 500, "c": 444, "d": 500, "e": 444, "f": 278,
    "g": 500, "h": 500, "i": 278, "j": 278, "k": 444, "l": 278, "m": 722, "n": 500, "o": 500, "p": 500, "q": 500,
    "r": 389, "s": 389, "t": 278, "u": 500, "v": 444, "w": 667, "x": 444, "y": 444, "z": 389,
}

# class of a text -> (font size, table, width of one letter when the font has one width)
SIZES = {"ts-name": 16, "ts-text": 14, "ts-small": 12, "ts-code": 13}


def letter(char, bold=False, italic=False, mono=False):
    """Width of one letter, for a font size of 1."""
    if mono:
        return 0.6
    if italic:
        return ITALIC.get(char, 500 if char.isdigit() else REGULAR.get(char, 556) * 0.9) / 1000
    table = BOLD if bold else REGULAR
    if char in table:
        return table[char] / 1000
    if char.isdigit():
        return 0.556
    if char.isspace():
        return 0.278
    if char.isupper():
        return 0.7
    return 0.556


def width(text, size=14, bold=False, italic=False, mono=False):
    return sum(letter(c, bold, italic, mono) for c in text) * size


def width_in_class(text, cls="ts-text"):
    """Width of a plain text in one class of the style."""
    return width(text, SIZES.get(cls, 14), bold=(cls == "ts-name"), mono=(cls == "ts-code"))
