# Spectrum

**Best for:** the amplitude of a signal at each frequency: harmonics, the bands of a modulation, the lines of a clock.

**Not for:** a continuous gain against the frequency: draw a plot or a Bode plot.

## Grid

- **The frequency axis is at the bottom.** Choose a round step: one harmonic is 50.
- **An amplitude of 1 is 170.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A line of the spectrum | A vertical line (`ts-wire`) from the axis, a dot at its top and its value above. |
| The axes | Thin lines with an arrow. |
| A frequency | Its name under the axis: a multiple of the first one, or a value with its unit. |
| A band or a limit | A dashed line (`ts-ref`) with its name. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **Say what the amplitude is relative to,** or give its unit.
- **A frequency with no line has no line:** do not draw a dot on the axis.
- **For a scale in decibels,** say so in the name of the axis.

## Order of the drawing

1. Light lines.
2. Lines of the spectrum.
3. Axes.
4. Numbers and names.

## Anti-patterns

- A smooth curve through the tops of the lines.
- Bars as in a bar chart.
- Twenty lines with a value above each.

## Check list

1. Each line is at its frequency.
2. The height of each line fits its value.
3. The axis says if the scale is linear or in decibels.

## Example

- `assets/example-spectrum-square-wave.svg`: the first five odd harmonics of a square wave.
  Its caption: "**Figure 1.** Spectrum of a square wave of frequency *f*<sub>0</sub>. Only the odd harmonics exist,
  and the harmonic *k* has an amplitude of 1/*k*."
