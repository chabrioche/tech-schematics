# Frame

**Best for:** the fields of a frame, a packet or a record, in bytes and in the order they are sent.

**Not for:** fields of a few bits in one word: draw a register map. Messages between two parts: draw a sequence diagram.

## Grid

- **The fields are in one row,** in the order they are sent. A field is 50 high.
- **The widths are not to scale:** 80 to 120 for a short field, about 260 for a long one.

## How to draw each thing

| Thing | How |
| --- | --- |
| A field | A rectangle with its name in bold, its size under it, and the offset of its first byte above its left side. |
| A field with a size that can change | A tint (`ts-main`), explained in the key. |
| The order | An arrow under the frame, with "sent first" and "sent last" under its ends. |
| A field in detail | A second row under the frame, with two thin lines from the corners of the field to the ends of this row. |

## Rules that keep it true

- **Take each field and each size from the specification.**
- **The offsets add up.** After a field with a size that can change, write the offset with a letter: 3 + N.
- **Say what the letter is,** in the caption.
- **Say the order of the bytes** in a field of several bytes, when the protocol defines it.

## Order of the drawing

1. Fields, with names, sizes and offsets.
2. The arrow of the order.
3. Key.

## Anti-patterns

- A field with no size.
- Widths to scale that leave no room for the names.
- Bits and bytes mixed with no word.

## Check list

1. Each offset is the sum of the sizes before it.
2. Each field has a name and a size.
3. The total size fits the specification.

## Example

- `assets/example-frame-serial.svg`: five fields, one with a size that can change.
  Its caption: "**Figure 1.** Frame of a serial protocol. *N* is the value of the length field. The widths are not
  to scale."
