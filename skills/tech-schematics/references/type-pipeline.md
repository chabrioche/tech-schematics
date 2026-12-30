# Pipeline

**Best for:** stages in a row that each give a result to the next: a build and release pipeline, a data pipeline, a tool chain.

**Not for:** a procedure with many decisions: draw a flowchart. Stages that repeat: draw a cycle.

## Grid

- **The stages are in one row,** from left to right. A stage is 120 by 60, one every 150.
- **What happens on a failure is under the stage.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A stage | A box with a name in bold and a few words under it, and a number on its top left corner. |
| The order | A short arrow (`ts-flow`) from each stage to the next one. |
| A failure | A dashed arrow (`ts-ref` with the arrow marker) that goes down to a gray box. |
| The kind of a stage | A tint, explained in the key: automatic or manual, for example. |

## Rules that keep it true

- **One row.** With more than six stages, group some of them.
- **Each stage has one arrow in and one arrow out,** except the first and the last.
- **The names are verbs or the names of the jobs** of the user.

## Order of the drawing

1. Arrows.
2. Stages and numbers.
3. What happens on a failure.
4. Key.

## Anti-patterns

- Stages on two rows that the eye must follow in a zigzag.
- An icon in each stage.
- A failure path for each stage: show the one that matters.

## Check list

1. The numbers go from left to right.
2. Each tint is in the key.
3. Each text fits in its box.

## Example

- `assets/example-pipeline-release.svg`: five numbered stages, a failure path and a key.
  Its caption: "**Figure 1.** Pipeline of a firmware release. (1) to (4) run alone on each change. (5) starts when
  a person approves it."
