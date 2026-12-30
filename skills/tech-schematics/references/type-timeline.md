# Timeline

**Best for:** dates in order: the milestones of a project, the versions of a product, the history of a standard.

**Not for:** tasks with a length: draw a schedule. Events between programs: draw a sequence diagram.

## Grid

- **One axis at y=110,** from left to right, with an arrow.
- **One milestone every 180,** from x=110, when the dates are regular or when only the order matters.
- **If the gaps between dates matter,** place each milestone at its true date, and say the scale in a comment: one month is 60.

## How to draw each thing

| Thing | How |
| --- | --- |
| The axis | A line of class `ts-flow`. |
| A milestone | A circle of radius 7 on the axis. |
| Its name | Above, in bold, with at most one short line under it. |
| Its date | Under the axis, in `ts-text`. |
| Where we are now | The circle of this milestone is `ts-main`, and the key says so. |

## Rules that keep it true

- **The dates are the ones that the user or the project gives.** Do not guess a date.
- **Write all the dates in the same form:** a month, a quarter, a full date or a version.
- **At most 6 milestones.** For more, cut the time in two figures.
- **If names overlap, put one name in two above the others,** 40 higher, with a thin line to its circle.

## Order of the drawing

1. The axis.
2. Milestones, from the left.
3. The key.

## Anti-patterns

- Milestones at regular places when one gap is ten times another, without a word about it.
- A date without a name.
- Decorations on the axis.

## Check list

1. The milestones are in the order of time.
2. Each one has a name and a date.
3. The key says what the tint means.

## Example

- `assets/example-timeline-project.svg`: four milestones on one year, and the one of today.
  Its caption: "**Figure 1.** Milestones of a hardware project, on one year."
