# Characteristic and operating point

**Best for:** the curve of a part and the line of the circuit around it: a diode and its resistor, a transistor and its load.

**Not for:** a gain against the frequency: draw a plot. Measured points: draw a scatter plot.

## Grid

- **The origin is at the bottom left.**
- **Choose round scales:** 1 V is 400, 1 mA is 10.
- **The frame of light lines ends at the largest values of the load line.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The characteristic | One path (`ts-wire`), computed from the formula or taken from the datasheet. |
| The load line | A dashed straight line (`ts-ref`) between its two ends on the axes. |
| The operating point | A dot where the two cross, the letter Q, and dotted guides (`ts-guide`) to both axes with the two values. |
| The axes | Thin lines with an arrow, the quantity in italics and its unit. |
| The key | One sample for each curve and for the point. |

## Rules that keep it true

- **Write the scale in the grid comment,** and compute each point from it.
- **The two ends of the load line** are the open-circuit voltage and the short-circuit current of the source.
- **Find the operating point by computation,** then draw it.
- **Say when the values are examples.**

## Order of the drawing

1. Light lines.
2. Guides.
3. Load line and characteristic.
4. Axes.
5. The point and its values.
6. Key.

## Anti-patterns

- A characteristic drawn by eye.
- An operating point that is not on both curves.
- Axes with no unit.

## Check list

1. The point is on the curve and on the line.
2. Its two values are written on the axes.
3. The ends of the load line fit the source and the resistor.

## Example

- `assets/example-loadline-diode.svg`: a diode, the load line of a source with a resistor, and the operating point.
  Its caption: "**Figure 1.** Operating point Q of a diode with a 1 V source and a 50 &Omega; resistor. Example
  values."
