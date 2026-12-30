# Geometry figure

**Best for:** a figure of plane geometry: a triangle, a circle, angles, lengths, a construction.

**Not for:** the sizes of a real part: draw a dimension drawing. Points with coordinates: draw a vector diagram.

## Grid

- **Put the longest side flat,** at the bottom.
- **Compute each point** from the lengths and the angles of the user.

## How to draw each thing

| Thing | How |
| --- | --- |
| The figure | One closed path. Tinted (`ts-main`) when it is the subject, with no fill (`ts-wire`) when other things are inside. |
| A point | A capital letter in italics, outside the figure. |
| A side | A small letter in italics at its middle, outside. |
| An angle | An arc (`ts-thin`) of radius 50 and a Greek letter. A right angle is a small square. |
| A construction line | A dotted line (`ts-guide`): a height, a bisector. |
| A relation | One line of text in a free corner. |

## Rules that keep it true

- **The figure is true:** a right angle is a right angle, two equal sides are equal.
- **In SVG, y goes down.** Subtract when a point goes up.
- **Equal things have equal marks:** one small tick on each of two equal sides.

## Order of the drawing

1. Figure.
2. Marks of the angles.
3. Construction lines.
4. Letters.
5. Relations.

## Anti-patterns

- A figure drawn by eye.
- Letters inside a small figure.
- A special case (a right or isosceles triangle) for a general statement.

## Check list

1. Each letter of the text is on the figure.
2. The side a is opposite the point A.
3. Each angle mark is at the right corner.

## Example

- `assets/example-geometry-right-triangle.svg`: a right triangle with its points, its sides, one angle and two relations.
  Its caption: "**Figure 1.** A right triangle *ABC*. The side *c* is the hypotenuse."
