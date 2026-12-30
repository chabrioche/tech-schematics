# Cycle

**Best for:** steps that repeat: a test loop, a control loop seen as steps, a release cycle, a review loop.

**Not for:** a loop of signals with a transfer function: draw a block diagram. A procedure that ends: draw a flowchart.

## Grid

- **Four steps around a centre:** top, right, bottom, left. A step is 140 by 50.
- **The loop turns clockwise, and starts at the top.**
- **For 3, 5 or 6 steps,** put them in a row from left to right, and draw the way back under the row.

## How to draw each thing

| Thing | How |
| --- | --- |
| A step | A box with a verb in bold and a few words under it. |
| The order | An arrow (`ts-flow`) from the side of a step to the side of the next one, with one corner. |
| A number | A small circle on the top left corner of each step. |
| What stops the loop | Two short lines of text in the centre. |
| A step of another kind | A tint, explained in the comment and in the caption or the key. |

## Rules that keep it true

- **Each step has one arrow in and one arrow out.**
- **Say what makes the loop stop,** in the centre or in the caption.
- **The steps are the ones of the user.** Do not add a step to reach four.

## Order of the drawing

1. Arrows.
2. Steps and their numbers.
3. The text of the centre.

## Anti-patterns

- A circle of curved arrows with no clear start.
- Arrows in both directions.
- A loop that never says when it stops.

## Check list

1. The arrows turn in one direction.
2. The numbers follow the arrows.
3. The figure says what stops the loop.

## Example

- `assets/example-cycle-test-bench.svg`: four numbered steps and the condition that ends the loop.
  Its caption: "**Figure 1.** Loop of a test bench. (1) Write a test. (2) Simulate. (3) Compare. (4) Fix the
  design, then start again."
