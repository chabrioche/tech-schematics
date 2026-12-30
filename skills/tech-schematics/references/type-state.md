# State machine

**Best for:** the states of a controller, of a protocol or of a driver, with the conditions that move it from
one state to the next.

**Not for:** the steps of a procedure: draw a flowchart. Above about 8 states, cut the machine, or group states.

## Grid

- **A state is a circle of radius 40.** Its centre is on a multiple of 20.
- **Leave at least 120 between two circles,** for the arrow and its condition.
- **The usual path goes from left to right** on one line. Returns go under it, loops on one state go above it.

## How to draw each thing

| Thing | How |
| --- | --- |
| A state | A circle, its name in capitals and in bold (`ts-name`), and its outputs under the name in `ts-small`. |
| A kind of state | A tint, with a key: for example `ts-main` for the states where the machine works. |
| A transition | A line of class `ts-flow`, from one circle to the other. It starts and ends on the circles. |
| A return | A curve: `M x1,y1 C x1,y1+80 x2,y2+80 x2,y2`, from the bottom of a circle to the bottom of another. |
| A loop on one state | A curve above the circle: `M cx-15,cy-37 C cx-35,cy-90 cx+35,cy-90 cx+15,cy-37`. |
| The reset | A dot of radius 4 and an arrow to the first state, with "reset" above it. |
| A condition | A text in `ts-small` beside the arrow, never on it. |

## Rules that keep it true

- **From each state, the conditions cover every case, and no two are true together.** If a state waits, draw its
  loop, or say in the caption that a state stays when no condition is true.
- **An arrow without a condition is always taken.** Use it only when it is the one arrow that leaves a state.
- **Say if the outputs depend on the state alone** (Moore: write them in the state) **or on the transition**
  (Mealy: write them after the condition, as "condition / output").
- **Use the names of the states and of the signals of the code or of the user.**

## Order of the drawing

1. Transitions.
2. The reset dot.
3. States, each with its name and its outputs.
4. Conditions.
5. The key.

## Anti-patterns

- A state that nothing leaves, when the machine never stops there.
- Two arrows from one state with conditions that can both be true.
- A condition written on its arrow, or far from it.

## Check list

1. Every state can be reached from the reset.
2. From each state, the conditions cover every case once.
3. Each arrow starts and ends on a circle, and each condition is beside its arrow.
4. The caption says if the machine is Moore or Mealy.

## Example

- `assets/example-state-transmitter.svg`: three states, a loop, a return and a reset.
  Its caption: "**Figure 1.** State machine of a serial transmitter (Moore). *n* is the number of bits that are
  sent."
