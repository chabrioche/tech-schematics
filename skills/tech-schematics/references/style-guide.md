# Style guide

This file is the only source of the style. Every schematic has the same `<style>` block, copied from here.
To change the look of all schematics, change this block, then copy it into each file.

The style is the one of a scientific publication or a datasheet: black on white, thin lines, a serif font,
quantities in italics.

## The style block

```css
/* STYLE: the same block in every schematic. Change the look here, not in the drawing. */
.ts       { font-family: 'STIX Two Text', 'Latin Modern Roman', 'Times New Roman', Times, 'Liberation Serif', serif; }
.ts-paper { fill: #ffffff; }
.ts-wire  { fill: none; stroke: #000000; stroke-width: 1.5; stroke-linecap: square; stroke-linejoin: miter; }
.ts-part  { fill: #ffffff; stroke: #000000; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-dot   { fill: #000000; }
.ts-thin  { fill: none; stroke: #000000; stroke-width: 0.75; }
.ts-ref   { fill: none; stroke: #000000; stroke-width: 0.75; stroke-dasharray: 5 3; }
.ts-guide { fill: none; stroke: #000000; stroke-width: 0.75; stroke-dasharray: 1.5 3; }
.ts-dim   { fill: none; stroke: #000000; stroke-width: 0.75; marker-start: url(#ts-arrow); marker-end: url(#ts-arrow); }
.ts-flow  { fill: none; stroke: #000000; stroke-width: 1.5; stroke-linejoin: miter; marker-end: url(#ts-arrow); }
.ts-hatch { fill: url(#ts-hatch); stroke: #000000; stroke-width: 1.5; stroke-linejoin: miter; }
.ts-text  { font-size: 14px; fill: #000000; }
.ts-small { font-size: 12px; fill: #000000; }
.ts-var   { font-style: italic; }
.ts-sub   { font-size: 70%; font-style: normal; }
.ts-mid   { text-anchor: middle; }
.ts-end   { text-anchor: end; }
```

## The classes

| Class | Use it for |
| --- | --- |
| `ts` | The `<svg>` element. It sets the font. |
| `ts-paper` | The white rectangle behind the drawing. |
| `ts-wire` | A wire, a signal, a line of a symbol. |
| `ts-part` | The body of a part, or a value of a bus: a white shape with a black outline. |
| `ts-dot` | A filled shape: a junction, an arrow head. |
| `ts-thin` | A thin line: an extension line, the bar of a fraction, an axis, a sign in a symbol. |
| `ts-ref` | A dashed line: the edge that a parameter is measured from, a lifeline, an asymptote. |
| `ts-guide` | A dotted line: an active edge of a clock, a grid line of a plot. |
| `ts-dim` | A dimension line, with an arrow head at each end. |
| `ts-flow` | A line that ends with an arrow head: a signal between two blocks, a transition, a message, a step. |
| `ts-hatch` | A hatched shape: a value that does not matter, a reserved field. |
| `ts-text` | A label. |
| `ts-small` | A smaller label: a value, a timing parameter, a value of a bus. |
| `ts-var` | A quantity, in italics. On a `<tspan>`. |
| `ts-sub` | An index, upright and smaller. On a `<tspan>` with `dy="3"`. |
| `ts-mid`, `ts-end` | A text that is centred on its `x`, or that ends at its `x`. |

## Rules

- **Black and white only.** A schematic must stay readable when it is printed or photocopied. Show a difference
  with the kind of line (solid, dashed, dotted, hatched), not with a colour.
- **Three line widths.** 1.5 for what the schematic is about, 0.75 for what explains it, and nothing else.
- **Two text sizes.** 14 for names, 12 for values and parameters.
- **No title in the drawing.** The title goes in `<title>`, and the caption goes in the `.html` file, as
  "Fig. 1. ...".
- **Classes have no parent selector.** Write `.ts-wire`, not `.ts .ts-wire`: a rule with a parent does not
  reach a symbol that is placed with `<use>`.
- **No CSS variable, no web font, no script.** The file must render the same in a browser, in a README and
  in a document tool.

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
