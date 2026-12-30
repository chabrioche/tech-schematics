# Register map

**Best for:** the fields of one register, the layout of a frame or of a packet header, a word of a protocol.
Anything that is a row of bits with names.

**Not for:** the list of all the registers of a device: use a table in the text. A register above 32 bits: cut it
into rows of 16 or 32 bits.

## Grid

- **One bit is 40 wide.** The most significant bit is on the left.
- **Bit *b* of a row of *n* bits starts at x = 80 + (*n* − 1 − *b*) × 40.** A field of *k* bits is *k* × 40 wide.
- **For 32 bits, use 20 for one bit,** and write only the numbers of the first and of the last bit of each field.
- **The names of the rows end at x=70:** Bit, Field, Access, Reset.

## How to draw each thing

| Thing | How |
| --- | --- |
| A field | A rectangle (`ts-part`), 40 high, with its name in the centre. |
| A reserved field | The same rectangle with the class `ts-hatch`, and no name. |
| The bit numbers | One above each bit, centred. |
| The access | Under the field: RW, RO, WO, W1C. A dash for a reserved field. |
| The reset value | Under the access. One digit for one bit, hexadecimal for more. |
| The name and the address | Above, the name on the left in bold (`ts-name`), the offset on the right. |
| The key | One sample of the hatching, with "reserved". |

## Rules that keep the map true

- **The fields cover every bit, once.** Add the widths: the sum is the width of the register.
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
- Bit 0 on the left without a word about it.
- A reserved field with an invented name.

## Check list

1. The widths of the fields add up to the width of the register.
2. Each field starts at the x that the grid gives for its highest bit.
3. Each field has a name or a hatching, an access and a reset value.
4. Every name, position and value comes from the user or the project.

## Example

- `assets/example-register-spi-ctrl.svg` and `.html`: a control register of 16 bits with six fields and two
  reserved fields.
