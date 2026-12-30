# Line chart

**Best for:** a few measured values in order: a time for each version, a count for each week.

**Not for:** the curve of a formula: draw a plot. Values with no order: draw a bar chart.

## Grid

- **The values stand on the axis at the bottom.** Choose a scale: for example 1 unit is 6.
- **One point every 80.**
- **Three or four numbers on the vertical axis,** with a light line for each.

## How to draw each thing

| Thing | How |
| --- | --- |
| The series | One path (`ts-wire`) through the points, with straight segments. |
| A point | A dot (`ts-dot`, r=3.5), its value above it, its name under the axis. |
| A limit | A dashed line (`ts-ref`) with its name at its right end. |
| The axes | One thin path. The name and the unit of the vertical axis are above it. |
| The key | One sample for each kind of line. |

## Rules that keep it true

- **Compute each y from the value and the scale.** Write the scale in the grid comment.
- **The vertical axis starts at 0,** or the figure says where it starts.
- **Straight segments between points.** A curve would show values that nobody measured.
- **Say when the values are examples,** in the caption.

## Order of the drawing

1. Light lines.
2. Limit.
3. Series, points, values.
4. Axes, numbers, names.
5. Key.

## Anti-patterns

- More than two series.
- A smooth curve through measured points.
- Twenty points with a value above each.

## Check list

1. Each point is at the y of its value.
2. Each point has a name under the axis.
3. The axis has a name and a unit.

## Example

- `assets/example-linechart-build-time.svg`: six values, a limit and a key.
  Its caption: "**Figure 1.** Build time for each version. Example values. Version 1.3 went above the limit, and
  version 1.4 added a cache."
