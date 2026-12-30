# Histogram

**Best for:** how many values fall in each class: a spread of measures, a tolerance, a distribution.

**Not for:** a number for each named thing: draw a bar chart.

## Grid

- **The bars stand on the axis and touch each other.** A class is 48 wide.
- **Choose a round scale:** 1 count is 8.
- **Seven to eleven classes.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A class | A rectangle (`ts-main`) as high as its count. |
| A value that matters | A dashed line (`ts-ref`) with its name: the mean, a limit. |
| The classes | The middle of a class under its bar, for one bar out of two. |
| The axes | One thin path, with the name of the count and of the quantity. |
| The key | What a bar is, with the width of a class. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **All the classes have the same width.**
- **The sum of the counts is the number of values,** and the caption gives it.
- **The count axis starts at 0.**

## Order of the drawing

1. Light lines.
2. Bars.
3. The dashed line.
4. Axes, numbers, names.
5. Key.

## Anti-patterns

- A space between the bars: it is a bar chart then.
- A smooth bell curve with no formula.
- Classes of different widths.

## Check list

1. Each bar has the height of its count.
2. The mean is where the computation puts it.
3. The quantity has its unit.

## Example

- `assets/example-histogram-output-voltage.svg`: nine classes and the mean.
  Its caption: "**Figure 1.** Output voltage of 79 boards. Example values."
