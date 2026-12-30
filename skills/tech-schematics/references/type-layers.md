# Layers

**Best for:** a stack where each layer uses the one under it: the layers of a firmware, a protocol stack, the levels of an architecture.

**Not for:** parts that talk in every direction: draw a block diagram. Parts inside other parts with no order: draw nested rectangles, with the same rules.

## Grid

- **One layer every 65, 50 high.** The highest layer is at the top.
- **The boxes go from x=140 to the right margin.** The names of the layers end at x=126.
- **Boxes of one layer have the same width,** with 12 between them. A box that serves the whole layer above is as wide as it.

## How to draw each thing

| Thing | How |
| --- | --- |
| A layer | One or several boxes on the same row. |
| A part | A box with its name in bold (`ts-name`), and at most one short line under it. |
| The name of a layer | At its left, right-aligned, in `ts-text`. |
| Who owns a part | A tint, with a key: for example your code, libraries, hardware. |
| A part that crosses several layers | A tall box at the right, over the rows that it serves. |

## Rules that keep it true

- **A layer uses only the layers under it.** If a part calls a part above it, the stack is wrong, or it is not a stack.
- **Put a part in the layer where the code or the standard puts it.** Do not move one to make the rows even.
- **Use the names of the project.** Do not add a layer because a typical system has one.

## Order of the drawing

1. The names of the layers.
2. The boxes, from the top.
3. The key.

## Anti-patterns

- A stack with one box in each layer and nothing to learn from it: a sentence is better.
- Arrows between all the boxes: the position already says who uses whom.
- Boxes of many widths without a reason.

## Check list

1. Each part is in the layer of its role.
2. No part uses a part above it.
3. Each tint is in the key, and each layer has a name.

## Example

- `assets/example-layers-firmware.svg`: four layers, three tints and a key.
  Its caption: "**Figure 1.** Layers of an embedded firmware. A layer uses only the layers under it."
