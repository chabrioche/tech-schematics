# Decision tree

**Best for:** a choice that follows from a few questions: which bus, which part, which method.

**Not for:** a procedure with actions: draw a flowchart. A hierarchy: draw a tree.

## Grid

- **One level every 100.** A question is 220 by 44, a result is 120 by 44.
- **The two branches of a question go down,** one at each side.

## How to draw each thing

| Thing | How |
| --- | --- |
| A question | A tinted box (`ts-main`) with a question that has two answers. |
| A result | A gray box (`ts-tool`) with the name of the choice in bold. |
| A branch | An arrow (`ts-flow`): from the bottom of the question down 26, across, then down to the next node. |
| An answer | A word above the horizontal part of the branch. |

## Rules that keep it true

- **Each question has two or three answers,** and each answer has a branch.
- **Each path ends on a result.**
- **No path goes back up.**
- **The questions are in the order that removes the most choices first.**

## Order of the drawing

1. Branches.
2. Questions.
3. Results.
4. Answers, key.

## Anti-patterns

- A question that is not a question.
- More than four levels.
- The same result at the end of every path: the tree is not needed.

## Check list

1. Each branch has its answer.
2. Each result is at the end of one path or more.
3. No box overlaps another one.

## Example

- `assets/example-decision-bus.svg`: two questions and three results.
  Its caption: "**Figure 1.** Choice of a serial bus. Start at the top, and follow the answers."
