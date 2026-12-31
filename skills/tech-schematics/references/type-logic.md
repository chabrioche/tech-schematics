# Logic schematic

**Best for:** a small combinational function, a few gates and flip-flops, the logic around a signal: an adder, a
decoder, a synchronizer, a clock gate.

**Not for:** a whole design: draw a block diagram. A function of more than about 12 gates: cut it. A behaviour in
time: draw a timing diagram.

## Grid

- **Signals go from left to right.** Inputs are on the left, outputs on the right, each with a `terminal`.
- **Gates of the same depth are in the same column.** Leave at least 80 between two columns for the wires.
- **Every pin and every corner of a wire is on a multiple of 20.** Wires are horizontal or vertical.
- **Wires that touch have a `junction` dot. Wires that cross without a dot do not touch.** Move a gate to avoid a
  crossing when you can. Some functions need a few.
- **Gates are white.** A logic schematic has no tint and no key.
- **A wire never goes along the side of a gate,** and never behind one.

## How to draw each thing

The gates follow IEC 60617-12, as the circuit symbols do: a gate is the rectangle `gate` with its function inside.

| Function | Text in the gate |
| --- | --- |
| AND | `&amp;` |
| OR | `&#8805;1` (≥1) |
| Exclusive OR | `=1` |
| Buffer | `1` |
| NAND, NOR, NOT | The same gate, with a `bubble` on its output |

The text is at 20 from the left side of the gate and 28 from its top.
For a gate with more than two inputs, draw a taller rectangle of class `ts-part`, with one input every 20.

The parts with a memory, and the multiplexer, have their own symbols:

| Part | Symbol |
| --- | --- |
| A flip-flop, a register | `dff`. With a reset: `dffr`. With an enable and a reset: `dffre` |
| A latch | `latch` |
| A choice between two signals | `mux` |

- **In a schematic of RTL, draw each register, latch and multiplexer with its symbol,** not as a box with a name.
  The clock triangle tells a flip-flop from a latch at once.
- **A register of several bits is one flip-flop symbol.** Write its width beside its output, as `[7:0]`.
- **Each flip-flop has its clock wire, and its reset wire if it has a reset.** Bring them from below, on two rails.
- **Logic that is not the subject stays a rectangle** of class `ts-part` with its function inside, as "+1".

## Rules that keep it true

- **Each input of a gate has one wire. Each wire has one source.**
- **Write the equation of each output under the schematic, and check it against the wires,** gate by gate.
- **Name each gate** (U1, U2) above it, and each signal at its terminal. The name of a signal is in italics.
- **Do not simplify or change the function** that the user gives. If you see a simpler form, say so in your answer.

## Order of the drawing

1. Wires, each with a comment that says what it connects.
2. Gates, each with its function.
3. Bubbles, junctions and terminals.
4. Labels.
5. Equations.

## Anti-patterns

- Two wires that cross with a dot by mistake, or that join without one.
- An input that is left without a wire.
- Gates placed at any height: align the inputs with the wires that come to them.
- A register drawn as a grey box with "FF" inside, or a latch drawn with a clock triangle.

## Check list

1. Each input of each gate has one wire, and each wire starts at a terminal, an output or a junction.
2. Each place where three wires meet has a junction. No crossing has one.
3. The equations under the schematic are the ones that the wires give.
4. No label is on a wire.

## Example

- `assets/example-logic-full-adder.svg`: a full adder with five gates, two crossings and its two
  equations.
  Its caption: "**Figure 1.** Full adder. Symbols as in IEC 60617-12: =1 is an exclusive OR, &amp; is an AND,
  &#8805;1 is an OR."
