# Wiring diagram

**Best for:** a cable or a harness: which pin of a connector goes to which pin of another one.

**Not for:** how a circuit works: draw a circuit. The pins of one part: draw a pinout.

## Grid

- **One connector at each side,** 100 wide. One pin every 40.
- **A wire** leaves its pin, goes 100 straight, changes row on 80, then goes 100 straight to its pin.
- **The number of a pin is at the side of the wires,** and the name of its signal at the other side.

## How to draw each thing

| Thing | How |
| --- | --- |
| A connector | A gray rectangle (`ts-tool`), with a thin line between the numbers and the names. Its reference in bold above it, and what it is under the reference. |
| A wire | One path (`ts-wire`) from pin to pin. |
| The colour of a wire | A word above the start of the wire (`ts-small`). Do not paint the wire. |
| The cable | One line of text under the drawing: its reference, its wires, its length. |
| A pin with no wire | The letters NC in place of the name, and no line. |

## Rules that keep it true

- **Take each pin from the datasheet or from the user.** Never guess the pins of a connector.
- **Every pin of each connector is drawn,** also the ones with no wire.
- **A wire has one start and one end.** For a wire that goes to two pins, draw a dot where it splits.

## Order of the drawing

1. Wires.
2. Connectors.
3. Numbers and names of the pins.
4. Colours and the line about the cable.

## Anti-patterns

- Wires in colour with no word: the figure fails in print.
- A connector with only the pins that are used.
- Wires that cross when the order of the pins lets them go straight.

## Check list

1. Each wire ends on the pin that the source gives.
2. The two ends of a wire have signals that fit.
3. The number of wires is the one in the line about the cable.

## Example

- `assets/example-wiring-sensor-cable.svg`: a cable of four wires between two connectors, with two pairs that cross.
  Its caption: "**Figure 1.** Cable W1 between the board and the sensor. The pins of J2 are not in the order of J1:
  the wires cross in pairs."
