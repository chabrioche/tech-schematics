# Bode plot

**Best for:** the gain and the phase of a filter, an amplifier or a loop against the frequency.

**Not for:** the gain alone: draw a plot. Measured points with no formula: draw a scatter plot or a line chart.

## Grid

- **Two frames, one above the other, with the same frequency axis.** The gain is at the top, the phase under it.
- **The frequency axis is logarithmic:** one decade is 120.
- **Each frame is 120 high.** Choose a round scale: 1 dB is 2, 1 degree is 1.

## How to draw each thing

| Thing | How |
| --- | --- |
| A curve | One path (`ts-wire`), computed from the formula: four points for each octave or more. |
| The asymptotes | Dashed straight lines (`ts-ref`). |
| A frequency that matters | One dotted line (`ts-guide`) through both frames, and a dot on each curve with its value. |
| The frames | Thin rectangles, drawn after the curves, with light lines for the numbers. |
| The key | One sample for each kind of line. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **Give the formula in the caption.**
- **A slope has a name:** write "-20 dB/decade" near it.
- **The same decades in both frames.**

## Order of the drawing

1. Light lines.
2. The dotted line of the frequency.
3. Asymptotes and curves.
4. Frames.
5. Dots, numbers, names of the axes.
6. Key.

## Anti-patterns

- A curve drawn by eye.
- A linear frequency axis.
- The gain and the phase in one frame with two scales.

## Check list

1. The gain is -3 dB at the cut-off frequency of a first-order filter.
2. The phase at this frequency fits the formula.
3. Each axis has a name and a unit.

## Example

- `assets/example-bode-low-pass.svg`: the gain and the phase of a first-order low-pass filter.
  Its caption: "**Figure 1.** Bode plot of a first-order low-pass filter, *H* = 1 / (1 + j *f* / *f*<sub>c</sub>),
  with *f*<sub>c</sub> = 1 kHz."
