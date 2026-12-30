# Memory map

**Best for:** the regions of an address space: the memory of a microcontroller, the partitions of a flash, the sections of a program, the layout of a file.

**Not for:** the bits of one register: draw a register map.

## Grid

- **One column, 200 wide,** from x=200.
- **The highest address is at the top,** unless the document does the opposite: then say so in the caption.
- **The heights are not to scale:** a region is 60 high, a reserved space is 40 high. Say so in the caption.

## How to draw each thing

| Thing | How |
| --- | --- |
| A region | A rectangle (`ts-part`) with its name in bold. |
| A reserved space | A rectangle of class `ts-hatch`, with no name. |
| An address | At the left, right-aligned at x=188, at the height of the bottom side of the region that starts there. |
| A size | At the right of the region, in `ts-small`. |
| A detail of one region | A second column at the right, joined by two thin lines to the top and to the bottom of the region. |

## Rules that keep it true

- **Take every address and every size from the datasheet, the linker script or the user.** Do not write an address from memory.
- **The regions do not overlap, and the addresses grow in one direction.**
- **Check each size:** the end address less the start address.
- **Write all the addresses in the same form:** `0x2000 0000`.

## Order of the drawing

1. Regions, from the top, each with its address and its size.
2. The key.

## Anti-patterns

- Addresses that go up and down.
- A size that does not match its two addresses.
- A region drawn larger to look important, without a word about the scale.

## Check list

1. The addresses are in order.
2. Each size is the difference of its two addresses.
3. Each address is in the source that the user gave.

## Example

- `assets/example-memory-microcontroller.svg`: three regions, two reserved spaces and a key.
  Its caption: "**Figure 1.** Memory map of a microcontroller. The heights are not to scale."
