# Dimension drawing

**Best for:** the outline of a part with its sizes: a board with its mounting holes, a panel cut-out, a footprint, a bracket.

**Not for:** a drawing to make the part from: use a CAD tool. A view in 3D.

## Grid

- **Choose a scale with a round number, and write it in a comment:** 1 mm is 3.
- **Centre the part,** and leave 100 around it for the dimensions.
- **Compute every x and y from the sizes:** x = x0 + scale × value.

## How to draw each thing

| Thing | How |
| --- | --- |
| The part | A shape of class `ts-main`. |
| A hole | A circle (`ts-part`) with two thin lines that cross at its centre. |
| A dimension | Two thin extension lines that start 4 from the part, one line of class `ts-dim` between them, and the value above the line or beside it. |
| A note | A thin line from a detail to a text: "4 × ⌀ 3.2". Write × as `&#215;` and ⌀ as `&#8960;`. |
| The unit | Once, at the bottom right: "Dimensions in mm". |

## Rules that keep it true

- **The sizes are the ones of the user or of the datasheet.** Never measure them on a picture.
- **Give each size once.** Do not give a size that the reader can add from two others.
- **Dimension lines are outside the part,** and do not cross each other: the smaller ones are nearer to the part.
- **The drawing is to scale.** If one size is not, underline its value and say so.

## Order of the drawing

1. The part and its holes.
2. Dimensions, from the nearest to the farthest.
3. Notes.
4. The unit.

## Anti-patterns

- A value without its two extension lines.
- A dimension line across the part.
- The same size given twice with two values.

## Check list

1. Each length in the drawing is scale × its value.
2. Each dimension has two extension lines and one value.
3. The unit is written once.

## Example

- `assets/example-dimension-board.svg`: a board of 100 by 60 mm with four holes and four dimensions.
  Its caption: "**Figure 1.** Outline of a board with its four mounting holes."
