# Probability tree

**Best for:** events that follow each other, with the probability of each outcome: a test, a draw, a chain of failures.

**Not for:** a choice by questions: draw a decision tree. A hierarchy: draw a tree.

## Grid

- **The root is at the left.** Each event is one column, 200 apart.
- **The results are in one column at the right,** 80 apart.
- **A node is in the middle of its children.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A branch | A straight line (`ts-wire`) from a node to an outcome, with its probability above the line. |
| A node | A dot (`ts-dot`), with the name of the outcome near it. |
| A result | A box with the product of the probabilities on its path. |
| The paths that matter | A tint (`ts-main`) on their results. |

## Rules that keep it true

- **The probabilities of the branches of one node add up to 1.**
- **The results add up to 1.**
- **A probability on a branch is conditional:** it supposes the path before it.
- **Compute each product,** and write it with the same number of digits.

## Order of the drawing

1. Branches and probabilities.
2. Nodes and names.
3. Results.

## Anti-patterns

- Branches whose probabilities do not add up to 1.
- Percentages and fractions mixed.
- Three events of three outcomes: 27 results do not fit.

## Check list

1. Each node has branches that add up to 1.
2. Each result is the product of its path.
3. The caption says when the values are examples.

## Example

- `assets/example-probability-test.svg`: two events of two outcomes, and the four results.
  Its caption: "**Figure 1.** A test on a production line. An alarm has a probability of 0.019 + 0.0294 = 0.0484.
  Example values."
