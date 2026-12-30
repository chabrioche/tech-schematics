# Data model

**Best for:** the tables of a database, the records of a file format, the objects of an API and the links between them.

**Not for:** classes with methods: draw a class diagram. More than about 8 tables: show one part of the model.

## Grid

- **A table is 190 wide.** Its name is in a band of 30.
- **One line of 22 for each column:** its name at 10 from the left, its type at 96, and PK or FK at the right.
- **Leave at least 55 between two tables,** for the link and its two marks.

## How to draw each thing

| Thing | How |
| --- | --- |
| A table | A rectangle (`ts-part`), a band at its top (`ts-tool`), its name in bold. |
| A column | Three texts in `ts-small` on one line: name, type, key. |
| A link | A line (`ts-wire`) from the key of a table to the column that refers to it, with horizontal and vertical parts. |
| How many | `1` at the side of the key and `N` at the other side, above the line. For an optional link, write `0..1`. |

## Rules that keep it true

- **A link goes from a primary key to a foreign key,** at the height of these two columns.
- **Take the tables, the columns and the types from the schema.** Read the migration files or the code. Do not add a column.
- **Say in the caption what PK and FK mean,** and read one link in words: "one device has many sensors".
- **Show the columns that explain the model.** Say when a table has more.

## Order of the drawing

1. Links and their marks.
2. Tables, from the left.
3. Labels.

## Anti-patterns

- A link drawn between two tables without the columns that make it.
- `1` and `N` on the wrong sides.
- Tables placed so that links cross: put a table between the two that it joins.

## Check list

1. Each link starts at a PK and ends at an FK.
2. Each FK has a link.
3. Each name and type is in the schema.

## Example

- `assets/example-er-measurements.svg`: three tables and two links of one to many.
  Its caption: "**Figure 1.** Data model of a measurement system. PK is a primary key, FK is a foreign key. One
  device has many sensors, and one sensor has many readings."
