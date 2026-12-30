# Scatter plot

**Best for:** measured pairs of values and the trend between them: a drift, a correlation, a calibration.

**Not for:** values in order with one value for each step: draw a line chart. A formula: draw a plot.

## Grid

- **The origin is at the bottom left.** Choose round scales: 1 unit is 5.
- **Four or five numbers on each axis,** with a light line for each.

## How to draw each thing

| Thing | How |
| --- | --- |
| A measure | A dot (`ts-dot`, r=3.5). |
| The fitted line | A dashed line (`ts-ref`) from one side of the frame to the other, with its equation near it. |
| The axes | One thin path, the name of each quantity and its unit. |
| The key | One sample for a measure and one for the line. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **Compute the fitted line from the points** (least squares). Never draw it by eye.
- **Do not join the points.**
- **Say how many measures there are, and when they are examples.**

## Order of the drawing

1. Light lines.
2. Fitted line.
3. Points.
4. Axes, numbers, names.
5. Key.

## Anti-patterns

- A line through the first and the last point.
- More than forty points: the file is too long to write by hand.
- Points of two series with the same dot.

## Check list

1. Each dot is at the place of its two values.
2. The equation is the one of the drawn line.
3. Each axis has a unit.

## Example

- `assets/example-scatter-offset.svg`: twelve measures and their fitted line.
  Its caption: "**Figure 1.** Offset voltage of an amplifier against the temperature, with the line fitted by least
  squares. Example values."
