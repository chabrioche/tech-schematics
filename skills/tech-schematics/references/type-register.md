# Register map

**Best for:** the fields of one register, the layout of a frame or of a packet header, a word of a protocol.
Anything that is a row of bits with names.

**Not for:** the list of all the registers of a device: use a table in the text. A register above 32 bits: cut it
into rows of 16 or 32 bits.

## Grid

- **One bit is 44 wide.** The most significant bit is on the left.
- **Bit *b* of a row of *n* bits starts at x = 80 + (*n* − 1 − *b*) × 44.**
- **Each bit has its own cell.** Only a field of several bits is one cell, *k* × 44 wide for *k* bits.
- **For 32 bits, draw two rows of 16 bits:** bits 31 to 16, then bits 15 to 0 under them.
- **The names of the rows end at x=70:** Bit, Field, Access, Reset.

## How to draw each thing

| Thing | How |
| --- | --- |
| A bit | A cell (`ts-part`), 44 wide and 40 high, with its name in the centre. |
| A field of several bits | One cell as wide as its bits, with a short tick (`ts-thin`) at the top between two of its bits. |
| A reserved bit | One cell with the class `ts-hatch`, and no name. One cell for each reserved bit, never one wide cell. |
| The bit numbers | One above each bit, centred. |
| The access | Under each cell: RW, RO, WO, W1C. A dash for a reserved bit. |
| The reset value | Under the access. One digit for one bit, hexadecimal for more. |
| The name and the address | Above, the name on the left in bold (`ts-name`), the offset on the right. |
| The key | One sample of the hatching, with "reserved bit". |

## Rules that keep it true

- **The cells cover every bit, once.** Add the widths: the sum is the width of the register.
- **Do not merge bits that are not one field.** Two flags side by side are two cells, and so are two reserved bits.
- **Use the names, the positions, the access and the reset values that the user or the project gives.** Read them
  in the code or in the datasheet if you can. Do not invent a field.
- **A name that does not fit in its field goes above it,** with a thin line to the field. Do not make the text
  smaller.
- **Say the bit order if it is not the usual one.** The usual one is bit 0 on the right.

## Order of the drawing

1. The name of the register and its offset.
2. The names of the rows.
3. The bit numbers.
4. The fields, from the left, each with its access and its reset value.
5. The key, if a field is reserved.

## Anti-patterns

- A gap or an overlap between two fields.
- Several reserved bits, or several flags, in one wide cell.
- Bit 0 on the left without a word about it.
- A reserved field with an invented name.

## Check list

1. The widths of the cells add up to the width of the register.
2. A cell wider than one bit is one field of several bits.
3. Each field starts at the x that the grid gives for its highest bit.
4. Each cell has a name or a hatching, an access and a reset value.
5. Every name, position and value comes from the user or the project.

## Example

- `assets/example-register-spi-ctrl.svg`: a control register of 16 bits: five flags, one field of 4 bits and seven
  reserved bits, each in its own cell.
  Its caption: "**Figure 1.** Control register SPI_CTRL of an SPI controller, 16 bits. Each bit has its own cell,
  and DIV is one field of 4 bits. Hatched bits are reserved: write 0, ignore on read."
