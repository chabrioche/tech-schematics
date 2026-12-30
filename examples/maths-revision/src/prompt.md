# Prompt

```text
Write revision sheet 4 for my mathematics students in src/revision-sheet.md, then export it to a clean PDF
beside the src folder.
Write it as a scientific document: a summary first, numbered sections, numbered equations,
and a caption for each figure and each table.
Give each result as a theorem, a definition or a rule, then a worked example.
Four parts, each with one figure drawn with the tech-schematics skill, as SVG files in the same folder:

1. The right triangle: a triangle ABC with the right angle at C, a = 3, b = 4, c = 5, and the angle
   alpha at A. Pythagoras and the tangent.
2. The sum of two vectors: u = (3, 1) and v = (2, 3), with the parallelogram.
3. Intervals: solve -5 <= 2x - 1 < 5 and show the solutions on a number line.
4. A probability tree: a bag with 3 red and 2 blue marbles, two marbles taken, none put back.
   Mark the paths with one marble of each colour, and give the probability of each event in a table.

End with four short exercises and their answers.
```

## What the agent made

- [revision-sheet.pdf](../revision-sheet.pdf), from [revision-sheet.md](revision-sheet.md).
- [right-triangle.svg](right-triangle.svg): a geometry figure, from `example-geometry-right-triangle`.
- [vector-sum.svg](vector-sum.svg): a vector diagram, from `example-vectors-sum`.
- [interval.svg](interval.svg): a number line, from `example-numberline-interval`.
- [probability-tree.svg](probability-tree.svg): a probability tree, from `example-probability-test`.
