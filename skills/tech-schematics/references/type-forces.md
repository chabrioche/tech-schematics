# Force diagram

**Best for:** the forces on one body: a block on a slope, a hanging mass, a lever.

**Not for:** vectors with coordinates: draw a vector diagram. The sizes of a part: draw a dimension drawing.

## Grid

- **Draw the support first:** the ground, the slope, the cable.
- **Every force starts at the centre of the body,** or at the point where it acts.
- **Choose a scale for the forces,** so that the longest arrow is about 100.

## How to draw each thing

| Thing | How |
| --- | --- |
| The support | A tinted shape (`ts-tool`). |
| The body | A simple shape (`ts-part`): a rectangle, a circle. On a slope, compute its four corners with the angle. |
| A force | An arrow (`ts-flow`) in the direction of the force, with a letter in italics at its end. |
| An angle | An arc (`ts-thin`) and its value. |
| A relation | One or two lines of text in a free corner. |

## Rules that keep it true

- **One body.** Draw only the forces that act on it.
- **The directions are exact:** the weight is vertical, the normal force is at a right angle to the surface.
- **The lengths compare:** a larger force has a longer arrow.
- **At rest, the forces add up to zero:** check it with the lengths.

## Order of the drawing

1. Support and angle.
2. Body.
3. Forces.
4. Letters.
5. Relations.

## Anti-patterns

- Forces that start at different corners with no reason.
- A rotated shape made with a `transform`: compute the points.
- The forces of two bodies on one figure.

## Check list

1. The normal force is at a right angle to the surface.
2. Each force has a letter.
3. The sum fits the state of the body.

## Example

- `assets/example-forces-slope.svg`: a block at rest on a slope, with three forces.
  Its caption: "**Figure 1.** Forces on a block at rest on a slope: its weight *P*, the normal force *N* and the
  friction *f*."
