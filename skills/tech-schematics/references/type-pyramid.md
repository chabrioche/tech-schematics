# Pyramid

**Best for:** levels where each one is wider than the one above it: a test pyramid, levels of a specification, a funnel.

**Not for:** layers that use each other: draw layers. Exact numbers: draw a bar chart.

## Grid

- **A triangle 400 wide and 210 high.**
- **Three levels, each 70 high.** For four levels, each one is 50 high.
- **The notes are at the right,** one for each level.

## How to draw each thing

| Thing | How |
| --- | --- |
| The top level | A triangle (a path). |
| Another level | A trapeze (a path). Its top side is the bottom side of the level above it. |
| A name | In bold, in the centre of the level. |
| A note | A thin line from the level to a few words of `ts-small` text. |
| The level that matters | A tint (`ts-main`). |

## Rules that keep it true

- **The width has a meaning:** more things, or a wider scope. Say which one in the caption.
- **Three to five levels.**
- **For a funnel,** turn the triangle upside down.

## Order of the drawing

1. Levels, from the top.
2. Names.
3. Notes.

## Anti-patterns

- Levels with widths to scale of numbers: it is a chart then.
- A pyramid for things that have no order.
- A long name in the top level: it does not fit.

## Check list

1. The sides of the levels are on two straight lines.
2. Each name fits in its level.
3. The caption says what the width means.

## Example

- `assets/example-pyramid-tests.svg`: three levels, with a note for each.
  Its caption: "**Figure 1.** Levels of tests. A wide level has many tests: write most of the tests at the base."
