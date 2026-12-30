# Before and after

**Best for:** the same thing in two states: before and after a change, without and with a part, a wrong way and a right way.

**Not for:** more than two states: draw a timeline or a state machine. Numbers only: draw a comparison table.

## Grid

- **Two panels of the same size, side by side,** with 20 between them.
- **The same things are at the same place** in both panels.

## How to draw each thing

| Thing | How |
| --- | --- |
| A panel | A light frame (`ts-light`) and a name in bold at its top. |
| The content | A small drawing of another type: a few boxes and arrows. |
| What changes | A tint (`ts-main`) in the second panel, explained in the key. |
| The result | One line of text under each drawing, and a number in `ts-small` under it. |

## Rules that keep it true

- **Only one thing changes** between the two panels.
- **The same words for the same things** in both panels.
- **A number under each panel has the same unit.**
- **Say when the numbers are examples,** in the caption.

## Order of the drawing

1. Panels and names.
2. The drawing of the left.
3. The drawing of the right.
4. Key.

## Anti-patterns

- Two panels that differ in ten places.
- Red for "before" and green for "after".
- Panels of different sizes.

## Check list

1. A thing that does not change has the same name in both panels.
2. The tinted thing is the one that changes.
3. Each panel has its result.

## Example

- `assets/example-compare-fifo.svg`: a chain of two boxes, then the same chain with one more box.
  Its caption: "**Figure 1.** A receiver without and with a FIFO of 16 bytes, at 8000 bytes each second. Example
  values."
