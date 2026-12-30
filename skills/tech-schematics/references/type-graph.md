# Dependency graph

**Best for:** what needs what: the files of a build, modules that import each other, tasks that wait for other tasks.

**Not for:** a strict hierarchy: draw a tree. Steps of a procedure: draw a flowchart.

## Grid

- **One column for each step,** 180 apart. A thing with no dependency is in the first column.
- **A node is 130 by 36,** one every 70 in a column.
- **Arrows go from left to right.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A node | A box with the name of the file or of the module, in `ts-code`. |
| A dependency | An arrow (`ts-flow`) with right angles, from a thing to the thing that needs it. |
| Several arrows into one node | They enter the same side 10 apart. |
| The kind of a node | A tint, explained in the key. |

## Rules that keep it true

- **Say what the arrow means,** in the key: "is needed by", or "imports".
- **No cycle,** unless the figure is there to show one. Then draw the arrow that closes it as a dashed line.
- **At most twelve nodes.**

## Order of the drawing

1. Arrows.
2. Nodes.
3. Key.

## Anti-patterns

- Arrows in both directions with no word.
- Diagonal arrows.
- Every file of a project: keep the ones that the text is about.

## Check list

1. Each arrow starts on a box and ends on a box.
2. No arrow goes from right to left.
3. The key says what an arrow means.

## Example

- `assets/example-graph-build.svg`: seven files in four columns, with a key.
  Its caption: "**Figure 1.** Files of a firmware build. An arrow goes from a file to the file that is built from
  it."
