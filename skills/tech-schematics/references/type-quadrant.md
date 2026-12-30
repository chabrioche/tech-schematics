# Quadrant chart

**Best for:** a few things placed on two axes, in four groups: value and effort, risk and impact, speed and cost.

**Not for:** numbers to read exactly: draw a bar chart or a plot. More than about 8 things: use a table.

## Grid

- **A square of 320 from (140,40),** cut in four by two light lines.
- **Each axis goes from low to high:** to the right, and up.
- **The name of each part is in its outer corner,** in bold.

## How to draw each thing

| Thing | How |
| --- | --- |
| The parts | Two light lines (`ts-light`) and the outline of the square (`ts-wire`). Tint the one part to look at first with `ts-main`. |
| The axes | Two lines of class `ts-flow` from the bottom left corner, each with its name, and a word at each end. |
| A thing | A dot of radius 4 and its name, at its right or at its left, on no line. |

## Rules that keep it true

- **The user gives the place of each thing,** or the two values that give it. Do not place a thing by feeling.
- **Say in the caption when the places are a judgement and not a measure.**
- **Name the four parts with words that say what to do or what it is.**

## Order of the drawing

1. The tinted part, the light lines and the outline.
2. The names of the parts.
3. The axes and their names.
4. The points.

## Anti-patterns

- A name of a point that crosses a line.
- Axes without a name.
- Points in the corners, where the names of the parts are.

## Check list

1. Each point is in the part that its two values give.
2. Each axis has a name and two ends.
3. No text crosses a line.

## Example

- `assets/example-quadrant-tasks.svg`: four tasks on two axes.
  Its caption: "**Figure 1.** Value and effort of four tasks. Example positions."
