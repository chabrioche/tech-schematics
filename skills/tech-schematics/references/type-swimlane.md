# Swimlane diagram

**Best for:** a process that goes through several people, teams or systems: a review, a release, a support request, a boot through several chips.

**Not for:** one actor: draw a flowchart. Messages between programs with their order only: draw a sequence diagram.

## Grid

- **One lane for each actor, 90 high.** The names of the lanes are in a column of 120.
- **Time goes from left to right.** A step is 130 by 44, in the lane of the actor that does it.
- **A step starts at least 20 after the start of the one before it.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The lanes | A frame (`ts-part`), a thin line between two lanes, and the name of each lane in bold. |
| A step | A rectangle with a verb first. Tint the steps that a machine does alone, and say so in the key or the caption. |
| The order | An arrow (`ts-flow`) from a step to the next one, with horizontal and vertical parts. |
| A condition | A word beside the arrow: pass, fail, approved. |
| A number | A small circle on the top left corner of each step, in the order of time. |

## Rules that keep it true

- **A step is in the lane of the one who does it.**
- **Every arrow that goes back has a condition.**
- **Follow the real process.** If the user describes what should happen and what does happen, ask which one to draw.
- **At most 4 lanes and about 8 steps.**

## Order of the drawing

1. The frame and the lanes.
2. Arrows.
3. Steps and their numbers.
4. Conditions.

## Anti-patterns

- A lane with no step.
- Arrows that cross: change the order of the lanes.
- A step that two actors share: cut it in two.

## Check list

1. Each step is in the right lane.
2. The numbers follow the arrows.
3. Each way back has its condition.

## Example

- `assets/example-swimlane-review.svg`: three lanes, four steps and one way back.
  Its caption: "**Figure 1.** Review of a change. (1) The developer opens a pull request. (2) The tests run. (3)
  The reviewer reads the change. (4) The developer merges it."
