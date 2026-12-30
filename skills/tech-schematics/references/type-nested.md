# Nested boxes

**Best for:** things inside other things: where a part is in a system, a scope, a boundary, a container.

**Not for:** things that use each other: draw layers. Children side by side under a parent: draw a tree.

## Grid

- **Each box is 50 inside the one around it** at the left and at the right, 50 lower at the top, and 15 higher at the bottom.
- **The name of a box is at its top,** in the centre, with a few words under it.

## How to draw each thing

| Thing | How |
| --- | --- |
| A box | A rectangle (`ts-part`), a name in bold and a line of `ts-small` text. |
| The box that the text is about | A tint (`ts-main`), explained in the key. |
| Two boxes side by side in one parent | The same size, with 20 between them. |

## Rules that keep it true

- **A box is inside another one only if it is really a part of it.**
- **Four levels at most.**
- **Draw from the outside to the inside,** so that each box is above its parent.

## Order of the drawing

1. Boxes, from the outside.
2. Names.
3. Key.

## Anti-patterns

- Arrows between the levels.
- A different tint for each level.
- A box that touches the side of its parent.

## Check list

1. Each box is fully inside its parent.
2. Each name is in the free band at the top of its box.
3. One box is tinted, or none.

## Example

- `assets/example-nested-shift-register.svg`: four levels, with the innermost one tinted.
  Its caption: "**Figure 1.** Where the shift register is. Each part is inside the one around it."
