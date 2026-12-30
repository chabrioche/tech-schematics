# Truth table and Karnaugh map

**Best for:** a logic function of 2 to 4 inputs: its table, its map, and the groups that give its equation.

**Not for:** the gates that build the function: draw a logic schematic. More than 4 inputs: write the equation.

## Grid

- **In the table, one row every 22.** The columns of the inputs are 40 apart, then a double line, then the output.
- **In the map, a cell is 50 by 50.** The columns are in Gray code: 00, 01, 11, 10. So are the rows of a map of 4 inputs.
- **The table is on the left, the map on the right,** with at least 100 between them.

## How to draw each thing

| Thing | How |
| --- | --- |
| The table | The names of the columns in italics, a line under them, then one row for each combination, in binary order. |
| The map | A frame (`ts-wire`), thin lines between the cells, one value in each cell. |
| The names of the inputs | Above the columns and at the left of the rows, with the values of each column and row in `ts-small`. |
| A group | A thin rectangle with round corners (`rx="14"`), 4 or 5 inside the cells that it holds. Draw the groups before the grid. |
| The equation | Under the map, with one term for each group. |

## Rules that keep it true

- **Compute each row of the table from the function.** Then fill the map from the table, cell by cell: the columns are not in binary order.
- **A group has 1, 2, 4 or 8 cells, in a rectangle.** It can go round the sides of the map.
- **Each 1 is in a group. Each group gives one term.**
- **Check the equation against three rows of the table.**

## Order of the drawing

1. The table.
2. The groups of the map.
3. The grid and the values of the map.
4. The names of the inputs.
5. The equation.

## Anti-patterns

- Columns of the map in binary order: 00, 01, 10, 11.
- A group of 3 cells.
- An equation with a term that no group gives.

## Check list

1. The table has every combination, in order.
2. Each cell of the map has the value of its row in the table.
3. The equation gives the right output for three rows.

## Example

- `assets/example-truth-majority.svg`: a function of three inputs, its table, its map with three groups and its equation.
  Its caption: "**Figure 1.** Truth table and Karnaugh map of the majority function. Each group of the map gives
  one term of the equation."
