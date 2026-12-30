# Flowchart

**Best for:** the steps of a procedure with its decisions: a driver function, a boot, a test, a calibration.

**Not for:** a machine that waits for events: draw a state machine. An exchange between several parts: draw a
sequence diagram. More than about 12 shapes: cut the procedure.

## Grid

- **The main path goes down, on one x.** One step every 80. Every corner is on a multiple of 20.
- **The other answer of a decision goes to the right,** then up for a loop, or down to join the main path.

## How to draw each thing

| Thing | How |
| --- | --- |
| The start, the end | A rectangle of 120 by 40 with `rx="20"`, of class `ts-tool`. |
| An action | A rectangle of 200 by 40, with a verb first: "Read RXDATA". |
| A decision | A diamond of class `ts-main`, 160 wide and 80 high, with a short question that has two answers. |
| The key | Three samples: start and end, action, decision. |
| An arrow | A line of class `ts-flow`, from the side of a shape to the side of the next one. |
| A loop | An arrow that ends on another arrow, between two shapes. |
| An answer | "yes" or "no" in `ts-small`, beside each arrow that leaves a decision. |

## Rules that keep it true

- **One start. Every path reaches an end,** or comes back to a shape above.
- **A decision has two arrows that leave it, and each has its answer.**
- **An action has one arrow that leaves it.**
- **Follow the code or the procedure of the user, step by step.** Do not add a check or an error path that is not
  there. If one seems to be missing, say so in your answer.
- **A text that does not fit in its shape is too long:** cut it into two actions, or use fewer words.

## Order of the drawing

1. Arrows.
2. The start and the end.
3. Actions.
4. Decisions.
5. Answers.
6. The key.

## Anti-patterns

- A decision with one arrow, or without its answers.
- Arrows that cross: move the side path to the other side.
- A loop without a way out.

## Check list

1. Each shape can be reached from the start, and each path ends or loops.
2. Each decision has two arrows, with "yes" and "no".
3. Each arrow ends on the side of a shape or on an arrow.
4. The steps are the ones of the code or of the procedure, in the same order.

## Example

- `assets/example-flowchart-transfer.svg`: two actions, one decision and a loop that waits.
  Its caption: "**Figure 1.** Transfer of one byte by the driver of an SPI controller."
