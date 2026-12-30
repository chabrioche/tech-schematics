# Bar chart

**Best for:** a few numbers to compare: a current in each mode, a size for each build, a time for each step.

**Not for:** a curve from a formula: draw a plot. More than about 8 bars or 2 series: use a plotting tool. Parts of a whole: use a table.

## Grid

- **The bars stand on the axis at y=220.** The frame goes from x=100 to x=580.
- **Choose a scale with round numbers, and write it in a comment:** 1 mA is 6. A bar of value *v* is scale × *v* high, and starts at y = 220 − scale × *v*.
- **One bar every 120, 60 wide,** from x=160. For more bars, use 80 and 40.

## How to draw each thing

| Thing | How |
| --- | --- |
| A grid line | A light line (`ts-light`) for each number on the axis. |
| A bar | A rectangle of class `ts-main`. All the bars have the same tint, unless a tint has a meaning. |
| Its value | Above the bar, centred, in `ts-small`. |
| Its name | Under the axis, centred. |
| The axes | One thin path, drawn after the bars. |
| The name of the value axis | Above its top, with the unit in brackets. Horizontal. |

## Rules that keep it true

- **The axis starts at 0.** A bar that starts elsewhere lies about the difference.
- **Compute the height of each bar.** Check one again when you finish.
- **The numbers are the ones of the user.** If they are an example, say "example values" in the caption.
- **Keep the order that has a meaning:** the order of the modes, of time, or from the largest to the smallest.

## Order of the drawing

1. Grid lines.
2. Bars, with their values and their names.
3. The axes.
4. Numbers, and the name of the axis.

## Anti-patterns

- A value axis that does not start at 0.
- A different tint for each bar.
- Bars without their values, when the reader needs the numbers.

## Check list

1. Each bar has the height that the scale gives.
2. The axis starts at 0 and has a unit.
3. Each number is the one that the user gave.

## Example

- `assets/example-chart-current.svg`: four bars with their values.
  Its caption: "**Figure 1.** Supply current of a board in each power mode. Example values."
