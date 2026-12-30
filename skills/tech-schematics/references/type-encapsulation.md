# Encapsulation

**Best for:** what each layer of a protocol stack adds to the data: headers, trailers, the name of each unit.

**Not for:** the fields of one header: draw a packet header. Layers of software with no data: draw layers.

## Grid

- **One row for each layer,** 56 apart, with the highest layer at the top.
- **The data of the application stay in the same column** in every row.
- **A header is 120 wide.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The data | A white box, at the same x in every row. |
| A header | A box at the left of what the layer gets. Tinted (`ts-main`) in the row of the layer that adds it, white under. |
| A trailer | A box at the right, tinted in the same way. |
| The layer | Its name in bold at the left of the row. |
| The unit | Its name in `ts-small` at the right: segment, packet, frame. |

## Rules that keep it true

- **Each row has all the boxes of the row above,** at the same places, plus what the layer adds.
- **The names are the ones of the protocol.**
- **The widths are not to scale.** Say so if the reader could think they are.

## Order of the drawing

1. Rows, from the top.
2. Names of the layers and of the units.
3. Key.

## Anti-patterns

- Arrows between the rows.
- A different tint for each protocol.
- Sizes in bytes in every box: draw a packet header for that.

## Check list

1. A box keeps its x from one row to the next.
2. Each row has one more header than the row above.
3. The key explains the tint.

## Example

- `assets/example-encapsulation-tcp-ip.svg`: four layers, three headers and one trailer.
  Its caption: "**Figure 1.** Encapsulation of a message sent with TCP/IP on Ethernet. Each layer adds its header
  to what the layer above gives it. FCS is the frame check sequence."
