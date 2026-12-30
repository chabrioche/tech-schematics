# Circuit

**Best for:** a stage with an op-amp, a filter, a divider, a supply, the link between two parts. A schematic that
explains how a circuit works, not one that a factory builds from.

**Not for:** a full board, a PCB layout, a netlist. Above about 15 parts, cut the circuit into stages and draw one
schematic for each.

## Grid

- **The signal goes from left to right.** Inputs and sources are on the left, outputs and loads on the right.
- **Voltage goes down.** The positive supply is at the top, the ground at the bottom.
- **A feedback path goes under or over the stage,** from right to left.
- **Wires are horizontal or vertical.** A wire turns at a right angle, on the grid.
- **Every pin and every corner is on a multiple of 20.** Leave at least 40 between two parts.
- **Parts are white.** A circuit has no tint and no key: the symbols say everything.

## How to draw each thing

- **A part has a name, and a value under it:** *R*<sub>1</sub> and 1 kΩ. Put them beside the part: under a
  horizontal part, on the right of a vertical one, 18 away from its centre line.
- **A part with a part number** has its reference (U1) and, if the user gives it, the part number under it.
- **A voltage is named at its node,** above the terminal or beside the source: *v*<sub>in</sub>, *v*<sub>out</sub>.
  Use a small letter for a signal that changes, and a capital for a constant: *V*<sub>CC</sub>.
- **A current has an arrow on its wire,** made with the `current` symbol, and its name beside the arrow.
- **One equation at most,** the one that the schematic is there to explain, in a free corner.

## Rules that keep it true

- **A wire that crosses another one does not touch it.** Wires that touch have a `junction` dot. Move a part to
  avoid a crossing: most small circuits need none.
- **Each ground has its own symbol.** Do not draw a long ground wire across the schematic.
- **An input or an output that goes out of the schematic ends with a `terminal`.**
- **Every part works as drawn:** each pin has a wire or a reason to be open, and the circuit does what the caption says.
- **Take each value and each part number from the user.** If one is missing, write the name alone.

## Order of the drawing

Write the file in this order, as in the example, with one comment before each group:

1. Wires, each with a comment that says what it connects.
2. Parts.
3. Junctions, terminals and current arrows.
4. Labels.
5. The equation, if there is one.

## Anti-patterns

- A wire at an angle, or a corner that is not on the grid.
- A label on a wire, or two labels that touch.
- A junction dot where two wires only cross, or no dot where they connect.
- A part number, a pin number or a value that nobody gave.
- A colour to show the signal path. Use the layout: the signal path is the straight line from left to right.

## Check list

1. Every wire starts and ends on a pin, a junction or a terminal.
2. Every place where three wires meet has a junction dot.
3. Every source and every part that needs one has a path to ground.
4. Every part has a name, and each name is used once.
5. The equation agrees with the values on the schematic.

## Example

- `assets/example-circuit-op-amp.svg`: a non-inverting amplifier, with a source, a feedback divider,
  a current arrow and the equation of the gain.
  Its caption: "**Figure 1.** Non-inverting amplifier. The feedback divider *R*<sub>1</sub>, *R*<sub>2</sub> sets
  the voltage gain *A*<sub>v</sub> = 11."
