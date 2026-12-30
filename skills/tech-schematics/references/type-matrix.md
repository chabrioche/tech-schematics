# Comparison table

**Best for:** a few things compared on the same criteria: three buses, two tools, four parts.

**Not for:** a table of more than six rows: write a Markdown table. Two criteria only: draw a quadrant chart.

## Grid

- **One row every 40.** The head is a gray band of 40.
- **Each text starts 12 after the start of its column.**
- **The first column holds the names** of the things that the table compares.

## How to draw each thing

| Thing | How |
| --- | --- |
| The table | One frame (`ts-part`), the band of the head (`ts-tool`), and a thin line between two rows. |
| A name of a column or of a row | In bold (`ts-name`). |
| A value | Plain text. A few words, a number with its unit, yes or no. |
| The best row | A tinted band (`ts-main`) behind the row, if the user chose one. |

## Rules that keep it true

- **Every cell has a value.** Write "no" or "none", not an empty cell.
- **The same unit in a whole column.**
- **No vertical lines.** The columns are aligned, and this is enough.
- **Take each value from a source,** and say in the caption when it is an order of magnitude.

## Order of the drawing

1. Frame, band and lines.
2. Names of the columns.
3. Rows.

## Anti-patterns

- Check marks and crosses with no word.
- A sentence in a cell.
- Ten columns.

## Check list

1. Each column has room for its longest value.
2. Each row has a value in each column.
3. The names are the ones of the user.

## Example

- `assets/example-matrix-buses.svg`: three things compared on four criteria.
  Its caption: "**Figure 1.** Three serial buses. Speeds are orders of magnitude: check the datasheet of each
  part."
