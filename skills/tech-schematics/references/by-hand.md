# By hand, without the tool

Read this file only when `scripts/ts.py` cannot run, because the machine has no Python. Each step of the skill
stays the same. Where a step runs the tool, do this instead.

## Copy the example

Copy the `.svg` file of the example into the project of the user, under a name that says what the schematic
shows. For a schematic that looks like no example, copy `assets/template.svg`: it has the style and every
symbol, and no drawing. Delete the symbols that the schematic does not use.

## Compute

- **The width of a text.** Count about 7 for each letter at size 14 (`ts-text`), 9 in bold at size 16
  (`ts-name`), 6 at size 12 (`ts-small`) and 8 in `ts-code`. A box is at least 20 wider than its text.
- **A curve.** Compute each point from the formula, with the scale of the grid comment: four points for each
  octave on a logarithmic axis, one point for each 10 on a linear axis. Write the values, do not guess them.
- **A key.** Follow "The key" in [style-guide.md](style-guide.md): add the widths of the samples and of the
  texts, and centre the whole.
- **A part that moves.** Add the same number to every `x`, `cx` and to every absolute x of a path. Then redraw
  the lines that join the part to the rest.
- **The size.** Leave at least 20 between the drawing and the frame, the same on both sides. Update `viewBox`,
  `width`, `height`, and the frame: the `ts-paper` rectangle, 1 smaller than the drawing.
- **The dark version.** Follow "A dark version" in [style-guide.md](style-guide.md).

## Check

Read the `.svg` file once more and check each point:

1. Every `href="#name"` has its definition in `<defs>`. A line of class `ts-flow` or `ts-dim` needs the marker
   `ts-arrow` there, and a `ts-hatch` shape needs the pattern `ts-hatch`.
2. The style block is the one of the style guide. No element has a `style`, `fill`, `stroke` or `font`
   attribute. Every class exists in the style block. The file loads no script, no font and no image.
3. No two labels are at the same place, no label is on a line, and no text goes out of its box.
4. Every line ends where it must: an arrow ends on the side of a shape, not before it and not inside it.
5. `viewBox`, `width`, `height` and the frame fit the drawing, and nothing is out of the frame.
6. The `<title>` and the `<desc>` are the ones of this schematic, not the ones of the example.
7. The check list of the type reference passes.

If you can open an image of the result, look at it. If you cannot, say that nobody has looked at the drawing.
