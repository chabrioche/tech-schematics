# Ray diagram

**Best for:** how light goes through a lens or on a mirror: the image of an object, a focus, a reflection.

**Not for:** the parts of an optical bench with their names: draw a block diagram.

## Grid

- **The optical axis is horizontal,** in the middle.
- **The lens is in the middle of the width.** Choose the focal length: 100.
- **The light goes from left to right.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The axis | A thin line. |
| A thin lens | A vertical line with an arrow at each end (`ts-dim`). For a diverging lens, say it in the caption. |
| A focus | A tick on the axis and the letter F. |
| A ray | A path (`ts-wire`) from the object to the image, with a number in a small circle. |
| The object and the image | An arrow (`ts-flow`) from the axis, with a word. |
| A distance | A dimension line (`ts-dim`) under the figure. |

## Rules that keep it true

- **Use the three rays that are easy:** parallel to the axis then through the focus, through the centre and straight, through the focus then parallel.
- **The image is where the rays cross.** Compute it with the lens formula, and check that the three rays meet there.
- **A ray changes direction only on the line of the lens.**
- **For a virtual image,** draw the back of the rays as dashed lines.

## Order of the drawing

1. Axis, lens, focus points.
2. Rays and numbers.
3. Object and image.
4. Distances.

## Anti-patterns

- Rays that do not meet at one point.
- A lens drawn as a thick curved shape with rays that bend inside.
- An image placed by eye.

## Check list

1. The three rays meet at the top of the image.
2. The distances fit the lens formula.
3. F and F′ are at the same distance from the lens.

## Example

- `assets/example-rays-converging-lens.svg`: an object at twice the focal length, three rays and the image.
  Its caption: "**Figure 1.** Image of an object at 2 *f* from a thin converging lens. (1) to (3) are the three
  rays that are easy to draw."
