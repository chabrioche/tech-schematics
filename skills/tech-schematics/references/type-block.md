# Block diagram

**Best for:** the parts of a system and the signals between them: a control loop, a signal chain, the
architecture of a chip or of a board, a clock tree.

**Not for:** the inside of a block: draw a circuit or a logic schematic. An order of events: draw a sequence
diagram.

## Grid

- **A block is a rectangle of 120 by 60,** or wider for a long name. Every side is on a multiple of 20.
- **Leave at least 40 between two blocks,** for the arrow.
- **The forward path goes from left to right on one line.** A feedback path comes back under it, from right to
  left.

## How to draw each thing

| Thing | How |
| --- | --- |
| A block | A rectangle, with its name in bold (`ts-name`) and at most one short line under it (`ts-small`). |
| The kind of a block | A tint, with a key: for example `ts-main` for the forward path and `ts-tool` for the feedback path. If the blocks are all of one kind, draw them white. |
| A signal | A line of class `ts-flow`: horizontal and vertical parts, an arrow on the side of the block it enters. |
| A signal that goes to two places | A `junction` dot where the line divides. |
| A sum or a difference | A circle of radius 15 (`ts-part`), with + or − beside each arrow that enters it. |
| A bus | The same line, with a short slanted line across it and its width beside it. |
| The name of a signal | Above its line, in italics if it is a quantity. |

## Rules that keep it true

- **Each arrow goes from the block that makes the signal to the block that uses it.**
- **Each block does one thing, and its name says what.** Use a noun: "Loop filter", not "Filtering".
- **Show one level.** Do not mix a whole subsystem and a single gate in the same diagram.
- **Use the names of the user or of the project.** Do not add a block that nobody named because a typical system
  has one.
- **Write the relation that the diagram explains,** if there is one, under it.

## Order of the drawing

1. Signals, each with a comment that says what it connects.
2. Blocks.
3. Junctions.
4. Labels.
5. The equation.
6. The key.

## Anti-patterns

- A line without an arrow: nobody knows which way the signal goes.
- An arrow that ends in the empty space, or inside a block.
- Blocks of many sizes without a reason.

## Check list

1. Each line starts on a block, a junction or an input, and ends with an arrow on the side of a block or at an
   output.
2. Each block has a name, at least one input and one output, except the sources and the loads.
3. Each point where a signal divides has a junction.
4. No label is on a line.
5. Each tint is in the key.

## Example

- `assets/example-block-pll.svg`: a phase-locked loop with three blocks in the forward path, a
  divider in the feedback path, and its equation.
  Its caption: "**Figure 1.** Phase-locked loop. When the loop is locked, the two inputs of the phase detector have
  the same frequency."
