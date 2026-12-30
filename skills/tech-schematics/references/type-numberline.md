# Number line

**Best for:** numbers in order on a line: an interval, a range of valid values, thresholds, a tolerance.

**Not for:** dates: draw a timeline. Two quantities: draw a plot.

## Grid

- **The line is horizontal.** One unit is 70.
- **One tick and one number for each unit.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The line | A thin line with an arrow at the right, and the name of the quantity at its end. |
| An interval | A tinted band (`ts-main`) on the line, 10 high. |
| An end that is in the interval | A full dot (`ts-dot`, r=6). |
| An end that is not in the interval | An empty circle (`ts-part`, r=6). |
| The name | The interval as a relation, above its middle. |
| The key | One sample for each kind of end. |

## Rules that keep it true

- **Each end is full or empty,** and the relation above says the same.
- **An interval with no end** goes to the arrow, or to the left edge of the line.
- **The ticks are evenly spaced.** For a logarithmic line, say so.

## Order of the drawing

1. Line, ticks, numbers.
2. Band.
3. Ends.
4. Name and key.

## Anti-patterns

- An end with no dot.
- Brackets in place of dots, with no word.
- Three intervals on one line with one tint.

## Check list

1. Each end is at its number.
2. Full and empty fit the relation.
3. The quantity has a name.

## Example

- `assets/example-numberline-interval.svg`: an interval with one end in it and one end out of it.
  Its caption: "**Figure 1.** The interval [&minus;1, 3) on the number line."
