# Plot

**Best for:** the curve of a formula or of a characteristic: the gain of a filter against the frequency, the
transfer curve of a stage, the charge of a capacitor, a diode characteristic.

**Not for:** measured data, a table of numbers, bars or sectors. This type draws an ideal curve that explains a
behaviour. For data, use a plotting tool.

## Grid

- **The frame is a rectangle** from x=100 to x=580 and from y=50 to y=230. Change its size by multiples of 20.
- **Choose a scale with round numbers, and write it in a comment** at the top of the drawing:
  one decade is 120, or 1 V is 40, or 1 dB is 3.
- **For a linear axis:** x = x0 + scale × value. **For a logarithmic axis:** x = x0 + 120 × log10(value / first value).
- **y goes down in SVG:** a larger value has a smaller y.

## How to draw each thing

| Thing | How |
| --- | --- |
| The frame | A thin rectangle (`ts-thin`), drawn after the curve. |
| A grid line | A light line (`ts-light`) for each value that has a number on an axis. |
| The key | One sample for each kind of line: the curve, the asymptotes. With several curves, use solid, dashed and dotted lines. |
| The curve | One path of class `ts-wire`, with a point every 10 on the x axis. |
| An asymptote, a limit | A dashed line (`ts-ref`). |
| A point to show | A dot of radius 3, with a short text beside it. |
| The numbers | In `ts-small`: under the frame, centred, and at its left, right-aligned. |
| The name of an axis | The quantity in italics and its unit in brackets. Under the frame for x, above its top left corner for y. Both are horizontal. |

## Rules that keep it true

- **Compute each point from the formula.** Do not draw a curve by eye. If you cannot compute, draw only the
  straight parts and the asymptotes, and say so.
- **Give the formula and the values of its parameters in the caption.**
- **The user gives the formula or the parameters.** Do not invent a cut-off frequency, a gain or a threshold.
- **Say when an axis is logarithmic,** by its numbers: 10, 100, 1 k, 10 k.
- **The curve stays inside the frame.** Choose the range of the axes for that.

## Order of the drawing

1. Grid lines.
2. Asymptotes.
3. The curve.
4. The frame.
5. Points and their texts.
6. Numbers, then the names of the axes.
7. The key.

## Anti-patterns

- A smooth curve that goes through no computed point.
- An axis without a unit, or with numbers that are not round.
- A name of an axis turned a quarter turn: every label is horizontal.

## Check list

1. Three points of the curve, computed again from the formula, are at the right place.
2. Each number on an axis is at the x or the y that the scale gives.
3. Each axis has a name and a unit.
4. The caption gives the formula and its parameters.

## Example

- `assets/example-plot-low-pass.svg`: the gain of a first-order low-pass filter on a logarithmic
  frequency axis, with its asymptotes and its −3 dB point.
  Its caption: "**Figure 1.** Gain of a first-order low-pass filter, |*H*| = 1 / &#8730;(1 + (*f* /
  *f*<sub>c</sub>)<sup>2</sup>), with *f*<sub>c</sub> = 1 kHz. The dashed lines are the asymptotes."
