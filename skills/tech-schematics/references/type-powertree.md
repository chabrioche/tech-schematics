# Power tree

**Best for:** how the supply of a board goes from its input to each load: converters, rails, currents.

**Not for:** the circuit of one converter: draw a circuit. Signals between blocks: draw a block diagram.

## Grid

- **One column for each step of conversion,** 190 apart. The power goes from left to right.
- **A box is 150 by 44.**
- **A rail splits on a vertical line,** 20 after the box that feeds it, with a dot.

## How to draw each thing

| Thing | How |
| --- | --- |
| The input | A white box with its voltage and its current. |
| A converter | A gray box (`ts-main`): its kind in bold, its output voltage and the most current it can give. |
| A load | A light gray box (`ts-tool`): its name and its current. |
| A rail | An arrow (`ts-flow`) with right angles, and its voltage near its start. |
| The key | One sample for each kind of box. |

## Rules that keep it true

- **Add the currents:** the loads of a rail must not need more than its converter can give.
- **For a switching converter,** the input current is not the output current: use the power and the efficiency.
- **Every load of the board is on the tree.**
- **Take each value from the datasheets,** or say that it is an example.

## Order of the drawing

1. Rails.
2. Input, converters, loads.
3. Voltages.
4. Key.

## Anti-patterns

- A converter with no current.
- Rails that cross.
- A load that hangs on no rail.

## Check list

1. Each rail has its voltage.
2. The sum of the loads of each rail is under the limit of its converter.
3. Each tint is in the key.

## Example

- `assets/example-powertree-sensor-board.svg`: an input, two converters and three loads.
  Its caption: "**Figure 1.** Power tree of a sensor board. The current under a converter is the most that it can
  give. Example values."
