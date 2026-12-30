# Schedule

**Best for:** tasks with a start and an end, and how they overlap: the plan of a project, of a test campaign, of a release.

**Not for:** dates without a length: draw a timeline. A plan of more than about 10 tasks: use a planning tool.

## Grid

- **One unit of time is 65 wide,** from x=180: a day, a week or a month. Say which one in the names of the columns.
- **One task every 34,** from y=70. A bar is 20 high.
- **A task from unit *a* to unit *b* starts at x = 180 + 65 × (*a* − 1) and is 65 × (*b* − *a* + 1) wide.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The time | The name of each unit above its column, and a light line (`ts-light`) between two units. |
| A task | Its name at the left, right-aligned at x=166, and a bar. |
| Who does it | A tint, with a key. |
| A milestone | A diamond (`ts-dot`) at its date, on its own row. |
| Today | A dashed vertical line (`ts-ref`) with "today" above it. |

## Rules that keep it true

- **Compute each bar from its start and its end.** Check one bar again when you finish.
- **Tasks are in the order of their start.**
- **Use the dates of the user.** If a task has no end, ask.
- **Do not draw links between tasks** unless the user asks: they make the figure hard to read.

## Order of the drawing

1. The names of the units and the light lines.
2. Tasks, from the top.
3. Milestones.
4. The key.

## Anti-patterns

- Bars that start at any x.
- A time axis without names.
- Twenty tasks in one figure.

## Check list

1. Each bar starts and ends at the x of its dates.
2. The tasks are in the order of their start.
3. Each tint is in the key.

## Example

- `assets/example-gantt-board.svg`: five tasks on eight weeks, two teams and one milestone.
  Its caption: "**Figure 1.** Schedule of a board on eight weeks. The diamond is the release."
