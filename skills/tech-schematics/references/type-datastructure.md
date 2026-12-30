# Data structure

**Best for:** how data are linked in memory: a linked list, an array, a binary tree, a ring buffer, a hash table.

**Not for:** the classes of a program: draw a class diagram. Tables of a database: draw a data model.

## Grid

- **The nodes are in one row,** one every 180. For a tree, one level every 80.
- **A node is 120 by 44:** 76 for the value and 44 for a pointer.
- **For an array,** the cells touch each other, with the index under each cell.

## How to draw each thing

| Thing | How |
| --- | --- |
| A node | A rectangle with a thin line between its fields. The value in `ts-code`. |
| A pointer | A dot in its cell, and an arrow (`ts-flow`) from the dot to the side of the node that it points to. |
| A null pointer | A short line to the word `null`. |
| A variable | Its name in `ts-code` above a dot, with an arrow to its node. |
| The names of the fields | Under the first node only, at the end of thin lines. |

## Rules that keep it true

- **Each pointer has one target,** or is null.
- **Show the state at one moment.** For an operation, draw two figures: before and after.
- **Three to five nodes** are enough to show the idea.

## Order of the drawing

1. Nodes and values.
2. Pointers.
3. Variables and the end.
4. Names of the fields.
5. Key.

## Anti-patterns

- An arrow that starts at the edge of a node, not in the cell of the pointer.
- Addresses in hexadecimal that say nothing.
- A long list with a "..." in the middle and no reason.

## Check list

1. Each arrow starts on a dot.
2. The last pointer is null, or the figure shows where it goes.
3. The values are the ones of the text.

## Example

- `assets/example-datastructure-linked-list.svg`: a list of three nodes, its head and its end.
  Its caption: "**Figure 1.** A linked list of three nodes. To read the list, start at `head` and follow the
  pointers until `null`."
