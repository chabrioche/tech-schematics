# Tree

**Best for:** a hierarchy where each thing has one parent: the modules of a design, the folders of a project, the parts of a product, a classification.

**Not for:** things with several parents or with loops: draw a block diagram. Choices and their results: draw a flowchart.

## Grid

- **One level every 90.** A node is 120 by 40.
- **Children of one parent are 200 apart, or 140 at the last level.** A parent is centred above its children.
- **For a tree of files,** use the other layout: one line of text every 26, each level 28 more to the right, with a thin line that goes down from the parent, then right to the child. Copy `assets/example-tree-files`.

## How to draw each thing

| Thing | How |
| --- | --- |
| A node | A rectangle (`ts-part`) with its name. The root is `ts-main`, with its name in bold. |
| A branch | A line (`ts-wire`): down 25 from the parent, across, then down to each child. No arrow. |
| A leaf that stands for many | A node with a name such as "12 more tests". |
| A file or a folder | In a tree of files: its name in `ts-text`, a folder in bold with `/` at its end. |

## Rules that keep it true

- **Each node has one parent.**
- **Children of one parent are things of the same kind,** in an order that has a reason: the order of the code, of the alphabet or of importance.
- **Take the names and the structure from the project:** read the folders or the code. Do not complete a tree from memory.
- **Above about 15 nodes, cut the tree,** or stop at a level and say so.

## Order of the drawing

1. Branches.
2. Nodes, level by level, from the top.
3. Labels.

## Anti-patterns

- A branch that crosses another one.
- Levels that are not aligned.
- A node alone under its parent at every level: it is a list, not a tree.

## Check list

1. Each node except the root has one branch to its parent.
2. Nodes of the same depth are at the same y.
3. Every name is the one of the project.

## Example

- `assets/example-tree-modules.svg`: a root, three children and two grandchildren.
  Its caption: "**Figure 1.** Module hierarchy of an SPI controller. A module holds the modules under it."
- `assets/example-tree-files.svg`: a tree of folders and files, as an indented list with thin lines. Use it for a file tree.
  Its caption: "**Figure 1.** Folders of a firmware project."
