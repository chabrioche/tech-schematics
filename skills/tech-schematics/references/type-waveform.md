# Waveform

**Best for:** the shape of one analog signal in time, as on an oscilloscope: a sine, a ramp, a pulse, with its sizes.

**Not for:** digital signals and their edges: draw a timing diagram. A quantity against something else than time: draw a plot.

## Grid

- **The time axis is at the zero of the signal.** The signal starts on the vertical axis.
- **Choose a round scale:** one period is 240, the peak value is 60.
- **Show two periods.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The curve | One path (`ts-wire`), one point every 5 on the x axis, computed from the formula. |
| The axes | Thin lines with an arrow, and the name of the quantity at the end. |
| A size | A dimension line (`ts-dim`) with its name and its value: the period between two peaks, the peak value from the axis. |
| A guide | A dotted line from the curve to a dimension line. |
| A level | A tick on the vertical axis and its value. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **Measure a period between two points of the same kind:** two peaks, or two rising crossings.
- **Say which value it is:** peak, peak to peak or RMS.
- **One signal.** For two signals, use two rows as in a timing diagram.

## Order of the drawing

1. Axes.
2. Guides.
3. Curve.
4. Dimension lines and their text.
5. Numbers.

## Anti-patterns

- A sine drawn with a few arcs.
- A grid like the screen of an oscilloscope.
- A value with no unit.

## Check list

1. The peaks are at the height of the peak value.
2. The dimension of the period spans exactly one period.
3. Each value has its unit.

## Example

- `assets/example-waveform-sine.svg`: two periods of a sine with its period and its peak value.
  Its caption: "**Figure 1.** A sine voltage of peak value *V*<sub>p</sub> = 2 V and of period *T* = 1 ms."
