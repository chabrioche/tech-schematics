# Phasor diagram

**Best for:** sine quantities of the same frequency as arrows: a voltage and a current, three phases, the voltages of an RLC circuit.

**Not for:** vectors in space or in a plane with coordinates: draw a vector diagram. A signal in time: draw a waveform.

## Grid

- **The origin is in the middle.** The real axis goes to the right, the imaginary axis up.
- **An angle is counted from the real axis and turns anticlockwise.**
- **Choose a scale for each kind of quantity:** for example 1 V is 16, 1 A is 110.

## How to draw each thing

| Thing | How |
| --- | --- |
| A phasor | An arrow (`ts-flow`) from the origin, with its letter in italics near its end. |
| The reference | The phasor on the real axis. Say which one it is. |
| An angle | An arc (`ts-thin`) of radius 50 between two phasors, with its name and its value. |
| A sum | Dotted lines (`ts-guide`) that close the parallelogram. |

## Rules that keep it true

- **Compute the end of each phasor** with the cosine and the sine of its angle. In SVG, y goes down: subtract the sine.
- **A positive angle is anticlockwise.** A current behind its voltage is drawn under it.
- **Phasors of different units have different scales:** only their angles compare.

## Order of the drawing

1. Axes.
2. Arcs.
3. Construction lines.
4. Phasors.
5. Letters and the note.

## Anti-patterns

- Angles drawn by eye.
- More than five phasors.
- A phasor that does not start at the origin, with no construction line.

## Check list

1. Each angle on the figure is the angle of the text.
2. The arrow that is behind is the one that the caption says.
3. Each phasor has a letter.

## Example

- `assets/example-phasor-inductive-load.svg`: a voltage, a current behind it, and the angle between them.
  Its caption: "**Figure 1.** Voltage and current of an inductive load. The current is 40&deg; behind the voltage."
