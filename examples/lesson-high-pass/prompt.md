# Prompt

```text
Write a short lesson on the RC high-pass filter in lesson.md, for students who know Ohm's law
and complex numbers.
Use the tech-schematics skill for two figures, as SVG files beside the lesson:
the circuit with the equation of its cut-off frequency, and its Bode plot from 1 Hz to 10 kHz.

Values: R = 10 kΩ, C = 100 nF. The source is a sine voltage v_in, and the output v_out is
across the resistor.
```

## What the agent made

- [lesson.md](lesson.md): the document.
- [high-pass-circuit.svg](high-pass-circuit.svg): a circuit, from `example-circuit-op-amp`, with the capacitor of
  `symbols.md`.
- [high-pass-bode.svg](high-pass-bode.svg): a Bode plot, from `example-bode-low-pass`. The agent computed the two
  curves again from the formula of the high-pass filter, and changed the scale of the phase.
