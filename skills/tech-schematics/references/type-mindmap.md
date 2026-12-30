# Mind map

**Best for:** the fields of a subject, seen at once: the parts of a project, the topics of a course.

**Not for:** a strict hierarchy with several levels: draw a tree. Steps in order: draw a flowchart.

## Grid

- **The subject is in the centre.**
- **Two branches at each side,** 180 from the centre, 90 above and 90 under. For six branches, add one at each side on the row of the centre.
- **The leaves are at the outer side of their branch,** one every 32.

## How to draw each thing

| Thing | How |
| --- | --- |
| The subject | A tinted box with round ends (`ts-main`, `rx` is half of the height), and a name in bold. |
| A branch | A gray box (`ts-tool`) with one or two words. |
| A link | A curve (`ts-wire`, a `C` command) from the top or the bottom of the subject to the inner side of the branch. |
| A leaf | Plain `ts-small` text at the end of a thin line. No box. |

## Rules that keep it true

- **Three levels at most:** subject, branches, leaves.
- **Two to four leaves for each branch.**
- **One or two words in each node.**

## Order of the drawing

1. Links.
2. Subject.
3. Branches.
4. Leaves.

## Anti-patterns

- Links that cross.
- A branch with one leaf, or with eight.
- A different colour for each branch.

## Check list

1. The left side and the right side have the same number of branches, or differ by one.
2. No text touches a line.
3. Every word is the one of the user.

## Example

- `assets/example-mindmap-project.svg`: a subject, four branches and two leaves for each branch.
  Its caption: "**Figure 1.** Parts of an embedded project. Each branch is one field of work."
