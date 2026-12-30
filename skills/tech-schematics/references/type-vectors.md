# Vector diagram

**Best for:** vectors in a plane with coordinates: a sum, a projection, a change of basis.

**Not for:** forces on a body: draw a force diagram. Sine quantities: draw a phasor diagram.

## Grid

- **The origin is at the bottom left.** One unit is 50.
- **One light line for each unit,** and its number on the axis.

## How to draw each thing

| Thing | How |
| --- | --- |
| A vector | An arrow (`ts-flow`) from its start to its end, with a letter in italics near its middle. |
| A construction | Dotted lines (`ts-guide`): the parallelogram of a sum, the foot of a projection. |
| A point | Its coordinates in `ts-small` near it. |
| The axes | Thin lines with an arrow, and the letters x and y. |

## Rules that keep it true

- **Compute the end of each vector from its coordinates.**
- **The result is drawn last,** above the others.
- **The same scale on both axes.**

## Order of the drawing

1. Light lines.
2. Axes and numbers.
3. Construction.
4. Vectors.
5. Letters.

## Anti-patterns

- A sum that does not close the parallelogram.
- Letters on the arrows.
- A grid with no number.

## Check list

1. Each arrow ends on the point of its coordinates.
2. The sum is the diagonal.
3. Each vector has a letter.

## Example

- `assets/example-vectors-sum.svg`: two vectors, their sum and the parallelogram.
  Its caption: "**Figure 1.** Sum of two vectors. *u* + *v* is the diagonal of the parallelogram built on *u* and
  *v*."
