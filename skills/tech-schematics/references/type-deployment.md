# Deployment diagram

**Best for:** which program runs on which machine, and how the machines talk: a product, a test set-up, a service.

**Not for:** the cables and the addresses: draw a network diagram. The parts of one program: draw a block diagram.

## Grid

- **One frame for each machine,** 190 by 190, one every 260.
- **The programs are boxes inside the frame,** 140 by 40, one every 56.

## How to draw each thing

| Thing | How |
| --- | --- |
| A machine | A light gray frame (`ts-tool`), its name in bold and what it is under the name. |
| A program | A white box inside the frame of its machine. |
| A link | A line (`ts-wire`) between two frames, with the protocol above it. |
| The key | One sample for a machine and one for a program. |

## Rules that keep it true

- **Each program is inside one machine.**
- **A link has a protocol.**
- **A machine is a real thing that runs code:** a board, a computer, a virtual machine, a container.

## Order of the drawing

1. Links.
2. Machines.
3. Programs.
4. Key.

## Anti-patterns

- Programs outside any machine.
- An icon for each machine.
- Links between programs and links between machines mixed with no word.

## Check list

1. Each link ends on the side of a frame.
2. Each frame says what kind of machine it is.
3. The names are the ones of the project.

## Example

- `assets/example-deployment-sensor-network.svg`: three machines, five programs and two links.
  Its caption: "**Figure 1.** Where the software of a sensor network runs. A frame is a machine, and a box in it is
  a program."
