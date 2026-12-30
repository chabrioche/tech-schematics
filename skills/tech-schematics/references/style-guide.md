# Style guide

This file is the only source of the style. Every schematic has the same `<style>` block, copied from here.
To change the look of all schematics, change this block, then copy it into each file.

The style is the one of a figure in a scientific article or in a good course: thin dark lines, white boxes, two
grays that have a meaning, a clear sans-serif font, quantities in italics, and no decoration.

The style has no colour: black, white and gray only. A schematic like this fits in any document, on screen and
in print. Colour is an option: see "Add a colour" below.

## The style block

```css
/* STYLE: the same block in every schematic. Change the look here, not in the drawing. */
.ts       { font-family: Helvetica, Arial, 'Liberation Sans', sans-serif; }
.ts-paper { fill: #ffffff; stroke: #c4c4c4; stroke-width: 1; }
.ts-wire  { fill: none; stroke: #111111; stroke-width: 1.5; stroke-linecap: square; stroke-linejoin: miter; }
.ts-part  { fill: #ffffff; stroke: #111111; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-main  { fill: #d6d6d6; stroke: #111111; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-tool  { fill: #f2f2f2; stroke: #111111; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-tag   { fill: #ffffff; stroke: #111111; stroke-width: 0.75; }
.ts-dot   { fill: #111111; }
.ts-thin  { fill: none; stroke: #111111; stroke-width: 0.75; }
.ts-light { fill: none; stroke: #c4c4c4; stroke-width: 1; }
.ts-ref   { fill: none; stroke: #111111; stroke-width: 0.75; stroke-dasharray: 5 3; }
.ts-guide { fill: none; stroke: #111111; stroke-width: 0.75; stroke-dasharray: 1.5 3; }
.ts-dim   { fill: none; stroke: #111111; stroke-width: 0.75; marker-start: url(#ts-arrow); marker-end: url(#ts-arrow); }
.ts-flow  { fill: none; stroke: #111111; stroke-width: 1.5; stroke-linejoin: miter; marker-end: url(#ts-arrow); }
.ts-hatch { fill: url(#ts-hatch); stroke: #111111; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-name  { font-size: 16px; font-weight: 700; fill: #111111; }
.ts-text  { font-size: 14px; fill: #111111; }
.ts-small { font-size: 12px; fill: #111111; }
.ts-code  { font-family: 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; font-size: 13px; fill: #111111; }
.ts-var   { font-family: 'STIX Two Text', 'Times New Roman', Times, 'Liberation Serif', serif; font-style: italic; font-size: 110%; }
.ts-sub   { font-size: 70%; font-style: normal; }
.ts-mid   { text-anchor: middle; }
.ts-end   { text-anchor: end; }
```

## The classes

| Class | Use it for |
| --- | --- |
| `ts` | The `<svg>` element. It sets the font. |
| `ts-paper` | The first rectangle of the drawing: a white background and a thin frame that separates the schematic from the text around it. |
| `ts-wire` | A wire, a signal, a link, a curve, a line of a symbol. |
| `ts-part` | A white shape with a dark outline: a part, a box, a value of a bus. |
| `ts-main` | The same shape in gray: the main thing of the schematic. |
| `ts-tool` | The same shape in light gray: a second kind of thing. |
| `ts-tag` | The small circle of a number. |
| `ts-dot` | A filled shape: a junction, an arrow head, a point of a chart, a node. |
| `ts-thin` | A thin line: an axis, a tick, an extension line, the arc of an angle, the bar of a fraction, a line inside a table. |
| `ts-light` | A light gray line: a grid line of a chart, the line above the key. |
| `ts-ref` | A dashed line: an edge that a parameter is measured from, a lifeline, an asymptote, a limit, a fitted line, an answer, a zone. |
| `ts-guide` | A dotted line that guides the eye: each active edge of a clock, a point down to its axis, a construction line. |
| `ts-dim` | A dimension line, with an arrow head at each end. |
| `ts-flow` | A line that ends with an arrow head: a signal between two blocks, a transition, a message, a step. |
| `ts-hatch` | A hatched shape: a value that does not matter, a reserved field. |
| `ts-name` | The name of a box, in bold. |
| `ts-text` | A label. |
| `ts-small` | A smaller label: a value, a condition, a few words under a name. |
| `ts-code` | Code, a file name, a command: in a font where each letter has the same width. |
| `ts-var` | A quantity, in italics and with serifs. On a `<tspan>`. |
| `ts-sub` | An index, upright and smaller. On a `<tspan>` with `dy="3"`. |
| `ts-mid`, `ts-end` | A text that is centred on its `x`, or that ends at its `x`. |

## Rules

- **A tint has a meaning, and the key says it.** Use `ts-main` for the main kind of thing and `ts-tool` for a
  second kind. Keep the same meaning in every schematic of a document. If a tint would mean nothing, do not use
  it: draw every box in white.
- **At most three kinds of boxes:** white, gray and light gray. For another difference, use the kind of line
  (solid, dashed, dotted, hatched) or the shape.
- **A schematic must stay readable in black and white.** A tint never carries alone something that the reader
  must know: a name, a line style or a shape says it too.
- **Two line widths.** 1.5 for what the schematic is about, 0.75 for what explains it. Light gray lines are 1.
- **Three text sizes.** 16 in bold for the name of a box, 14 for a label, 12 for a value or a few words.
- **A box has 1 to 4 words:** its name in bold, and at most one short line under it.
- **Compute, do not draw by eye.** A curve, a point, an angle or the height of a bar comes from its formula or
  its value. Write the scale in the grid comment at the top of the drawing, and keep it true.
- **A `transform` is only for a symbol** that is placed with `<use>`. For any other shape that turns, compute its
  points.
- **One arrow has one meaning.** For an exchange, draw two arrows, one in each direction.
- **No title in the drawing.** The title goes in `<title>`, and the caption is not in the file: you give it as text, as
  "Figure 1. ...". The first sentence says what the figure shows, the next one says how to read it.
- **Keep the frame.** The first shape is the `ts-paper` rectangle, half a unit inside the drawing:
  `<rect class="ts-paper" x="0.5" y="0.5" width="W-1" height="H-1"/>`. Leave at least 20 between the frame and
  the drawing.
- **Centre the drawing in its frame.**
- **Classes have no parent selector.** Write `.ts-wire`, not `.ts .ts-wire`: a rule with a parent does not
  reach a symbol that is placed with `<use>`.
- **No CSS variable, no web font, no script, no `id` outside `<defs>`.** The file must render the same in a
  browser, in a README and in a document tool.
- **Nothing moves.** A moving picture beside a text is hard to read.

## The key

Add a key when a tint, a line style or a symbol has a meaning that the labels do not already say. It goes at the
bottom of the drawing, under a light line, centred. For each meaning: one small sample, then 1 to 4 words.

```svg
<path class="ts-light" d="M20,300 H700"/>
<rect class="ts-main" x="238" y="317" width="30" height="16"/>
<text class="ts-text" x="276" y="330">forward path</text>
<path class="ts-ref" d="M400,325 H430"/>
<text class="ts-text" x="438" y="330">answer</text>
```

- The line is 20 from each side. The samples are 17 under the line, and the drawing ends 50 under the line.
- A sample of a box is 30 by 16. A sample of a line is 30 long. A sample of a circle has a radius of 7.
- Leave about 28 between the end of a text and the next sample.
- A schematic needs no key when the labels beside the shapes already say everything.

## Numbers

When a schematic shows steps, number them with small circles, and explain each number in the caption or in a
list under the figure. A reader must understand the schematic without a speaker.

```svg
<circle class="ts-tag" cx="230" cy="30" r="9"/>
<text class="ts-small ts-mid" x="230" y="34">1</text>
```

Put the circle on the top left corner of a box, or at the start of an arrow, never on a line that it would hide.

## How to write a quantity

```svg
<text class="ts-text" x="130" y="184"><tspan class="ts-var">v</tspan><tspan class="ts-sub" dy="3">in</tspan></text>
```

- The letter of a quantity is in italics: *v*, *R*, *t*, *A*.
- An index that is a word or a number is upright: *v*<sub>in</sub>, *R*<sub>1</sub>, *t*<sub>su</sub>.
- A unit is upright, with a space before it: 10 kΩ, 5 V, 20 ns. Write Ω as `&#937;` and µ as `&#181;`.
- The name of a part or of a signal is upright: U1, SCLK, MOSI.
- An active-low signal has a line above its name: `<tspan text-decoration="overline">CS</tspan>`.

## How to write a fraction

Two texts, centred on the same `x`, and one thin line between them:

```svg
<text class="ts-text ts-mid" x="534" y="317"><tspan class="ts-var">R</tspan><tspan class="ts-sub" dy="3">2</tspan></text>
<path class="ts-thin" d="M522,322 H546"/>
<text class="ts-text ts-mid" x="534" y="336"><tspan class="ts-var">R</tspan><tspan class="ts-sub" dy="3">1</tspan></text>
```

## Add a colour

The style has no colour, and most schematics need none. Add one only when the user asks for it, or when the
document already has an accent colour and the user wants the schematics to match.

- **Change one line of the style block:** the `fill` of `.ts-main`. For example `fill: #c9daf2;` for a pale blue.
- **Take a pale version of the colour,** so that black text stays easy to read on it. If the user gives a strong
  colour, mix it with white first.
- **One colour for a whole document.** The lines, the text and `ts-tool` stay black and gray.
- **Never put a colour on an element,** and never add a class for a second colour.
- **Say in the comment of the style block** which line you changed, so that the next person sees it.

The colour keeps the meaning of `ts-main`: the main kind of thing. The key still explains it, and the schematic
must still be clear when it is printed in black and white.

## A dark version

A page with a dark background needs a dark schematic. Because the whole look is in the style block, the dark
version of a schematic is the same file with another block. Copy `name.svg` to `name-dark.svg`, and replace
its `<style>` block with this one. Change nothing else.

```css
/* STYLE, dark version: for a file name-dark.svg. Only the colours change. */
.ts       { font-family: Helvetica, Arial, 'Liberation Sans', sans-serif; }
.ts-paper { fill: #111111; stroke: #555555; stroke-width: 1; }
.ts-wire  { fill: none; stroke: #f2f2f2; stroke-width: 1.5; stroke-linecap: square; stroke-linejoin: miter; }
.ts-part  { fill: #111111; stroke: #f2f2f2; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-main  { fill: #5c5c5c; stroke: #f2f2f2; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-tool  { fill: #2e2e2e; stroke: #f2f2f2; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-tag   { fill: #111111; stroke: #f2f2f2; stroke-width: 0.75; }
.ts-dot   { fill: #f2f2f2; }
.ts-thin  { fill: none; stroke: #f2f2f2; stroke-width: 0.75; }
.ts-light { fill: none; stroke: #555555; stroke-width: 1; }
.ts-ref   { fill: none; stroke: #f2f2f2; stroke-width: 0.75; stroke-dasharray: 5 3; }
.ts-guide { fill: none; stroke: #f2f2f2; stroke-width: 0.75; stroke-dasharray: 1.5 3; }
.ts-dim   { fill: none; stroke: #f2f2f2; stroke-width: 0.75; marker-start: url(#ts-arrow); marker-end: url(#ts-arrow); }
.ts-flow  { fill: none; stroke: #f2f2f2; stroke-width: 1.5; stroke-linejoin: miter; marker-end: url(#ts-arrow); }
.ts-hatch { fill: url(#ts-hatch); stroke: #f2f2f2; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-name  { font-size: 16px; font-weight: 700; fill: #f2f2f2; }
.ts-text  { font-size: 14px; fill: #f2f2f2; }
.ts-small { font-size: 12px; fill: #f2f2f2; }
.ts-code  { font-family: 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace; font-size: 13px; fill: #f2f2f2; }
.ts-var   { font-family: 'STIX Two Text', 'Times New Roman', Times, 'Liberation Serif', serif; font-style: italic; font-size: 110%; }
.ts-sub   { font-size: 70%; font-style: normal; }
.ts-mid   { text-anchor: middle; }
.ts-end   { text-anchor: end; }
```

On GitHub, show the right one for each theme:

```md
![What the schematic shows](docs/name.svg#gh-light-mode-only)
![What the schematic shows](docs/name-dark.svg#gh-dark-mode-only)
```

Make the dark version only when the user asks for it, or when the document already has dark figures.
