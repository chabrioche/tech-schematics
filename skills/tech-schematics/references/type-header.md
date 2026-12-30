# Packet header

**Best for:** the header of a network protocol in rows of 32 bits, as in an RFC: UDP, TCP, IP, your own protocol.

**Not for:** the bits of one register: draw a register map. Fields in bytes in a row: draw a frame.

## Grid

- **One row is 32 bits,** from x=100 to x=660: 1 bit is 17.5.
- **A row is 44 high.**
- **The bit 0 is at the left and is sent first.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A field | A rectangle as wide as its number of bits, with its name in bold. |
| The bit numbers | Above the first row, at the two ends of each field, with a tick every 8 bits. |
| The offset of a row | The number of its first byte, at its left. |
| What follows the header | A tinted row with a broken line at its bottom: its size can change. |
| A field of a few bits | Its name in `ts-small`, or a number in a circle that the caption explains. |

## Rules that keep it true

- **Take each field and each width from the specification,** and name it in the caption.
- **The widths of a row add up to 32.**
- **Say the order of the bits and of the bytes** when it is not the one of the network.

## Order of the drawing

1. Bit numbers and ticks.
2. Rows of fields.
3. The row of the data.
4. Offsets.
5. Key.

## Anti-patterns

- Fields that are not to scale.
- A row of 30 or 34 bits.
- A header with no source.

## Check list

1. Each row is 32 bits wide.
2. Each field has the width of the specification.
3. The offsets go up by 4.

## Example

- `assets/example-header-udp.svg`: the four fields of a UDP header and the data.
  Its caption: "**Figure 1.** Header of a UDP datagram (RFC 768). Each row is 32 bits, and the bit 0 is sent
  first."
