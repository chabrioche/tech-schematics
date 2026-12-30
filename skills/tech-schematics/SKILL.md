---
name: tech-schematics
description: Draws a clean, publication-style technical schematic from a template, as a self-contained HTML file and as an SVG file. Use it when the user asks for a circuit schematic, a timing diagram, a register map or a frame layout, a logic schematic, a state machine, a block diagram, a sequence diagram, a flowchart, a pinout, or the plot of a formula (a Bode plot, a characteristic), for a document, a datasheet, a README or a report. Not for a PCB layout, a simulation, a chart of measured data or an illustration.
---

# Tech schematics

Do not start from an empty file. Copy the example of the right type, and adapt it.

A schematic is one SVG drawing. It exists in two files with the same drawing:

- `name.svg`: the drawing alone, to put in a document or a README.
- `name.html`: the same drawing in a page with its caption, to open in a browser.

No tool, no script and no network are needed. Do not add any.

## 1. Choose the type

| The user wants | Type | Read | Copy |
| --- | --- | --- | --- |
| Parts and wires: an amplifier, a filter, a supply, an interface | Circuit | [type-circuit.md](references/type-circuit.md) | `assets/example-circuit-op-amp` |
| Signals in time: a protocol, a clock and its data, a sequence of edges | Timing diagram | [type-timing.md](references/type-timing.md) | `assets/example-timing-spi` |
| Bits with names: the fields of a register, a frame, a packet header | Register map | [type-register.md](references/type-register.md) | `assets/example-register-spi-ctrl` |
| Gates and flip-flops: a small logic function | Logic schematic | [type-logic.md](references/type-logic.md) | `assets/example-logic-full-adder` |
| States and the conditions between them | State machine | [type-state.md](references/type-state.md) | `assets/example-state-transmitter` |
| The parts of a system and their signals: a loop, a chain, an architecture | Block diagram | [type-block.md](references/type-block.md) | `assets/example-block-pll` |
| Who says what to whom, in order: a driver and its device, a handshake | Sequence diagram | [type-sequence.md](references/type-sequence.md) | `assets/example-sequence-flash-read` |
| The steps of a procedure and its decisions | Flowchart | [type-flowchart.md](references/type-flowchart.md) | `assets/example-flowchart-transfer` |
| The pins of a part or of a connector | Pinout | [type-pinout.md](references/type-pinout.md) | `assets/example-pinout-soic8` |
| The curve of a formula: a gain against the frequency, a characteristic | Plot | [type-plot.md](references/type-plot.md) | `assets/example-plot-low-pass` |

Two types can look alike. Signals on wires in time are a timing diagram, and messages in order are a sequence
diagram. A machine that waits for events is a state machine, and a procedure is a flowchart.

If no type fits, say so, and ask what the user wants to show. Do not force a request into a type.

Read the reference of the chosen type before you draw, and only this one.

## 2. Copy the example

Copy the `.svg` and the `.html` of the example into the project of the user, under a name that says what the
schematic shows. Read its comments: they say what each part draws and how to repeat it.

For a schematic that looks like no example, start from `assets/template.svg` and `assets/template.html`: they have
the style and every symbol, and no drawing.

## 3. Adapt it

Work in the `.svg` file first.

- **Keep the style block as it is.** Never put a colour, a font or a width on an element. Use the classes.
  [style-guide.md](references/style-guide.md) lists them.
- **Stay on the grid.** Every pin, every corner of a wire and every edge is on a multiple of 20, or as the
  reference of the type says.
- **Use the symbols.** Place one with `<use href="#name" x="..." y="..."/>`. If the schematic needs a symbol that the
  example does not have, copy its definition from [symbols.md](references/symbols.md) into `<defs>`. Do not draw a
  new shape for a part that has a symbol.
- **Write quantities as in a publication.** A quantity is in italics, its index is upright and lower, a unit is
  upright, with a space before it: *v*<sub>in</sub>, *R*<sub>1</sub>, 10 kΩ. The examples show how.
- **Every label is horizontal, and touches no line.**
- **One schematic shows one idea.** Above the size that the reference of the type gives, make two schematics.
- **Use only what the user or the project gives:** names, values, part numbers, pins, timing. Do not invent one.
  If something is missing, ask, or leave a name without a value.
- **Update the title, the description and the size:** `<title>`, `<desc>`, `viewBox`, `width`, `height`, and the
  white rectangle.

Then copy the whole `<svg>` element into the `.html` file, in place of the old one, and write the caption there.
The two files must hold the same drawing.

## 4. Check before you deliver

Read the `.svg` file once more and check each point:

1. Every `href="#name"` has its definition in `<defs>`.
2. No element has a `style`, `fill`, `stroke` or `font` attribute. No file loads a script, a font or an image.
3. No two labels are at the same place, and no label is on a wire, a part or an edge.
4. The schematic is true: every line ends where it must, and the check list of the type reference passes.
5. The `<svg>` in the `.html` file is the same as the `.svg` file.

If you can open an image of the result, look at it. If you cannot, say that nobody has looked at the drawing yet.

## 5. Deliver

Give the two files. Say in one or two lines what the user must check: the values that you were given, and anything
that you could not confirm.
