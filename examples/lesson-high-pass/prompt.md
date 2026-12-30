# Prompt

```text
Write a lesson on the RC high-pass filter in lesson.md, for students who know Ohm's law
and complex numbers, then export it to a clean PDF.
Use the tech-schematics skill for four figures, as SVG files beside the lesson:
the circuit with the equation of its cut-off frequency, its Bode plot from 1 Hz to 10 kHz,
the phasors at the cut-off frequency, and its pole-zero map.

Values: R = 10 kΩ, C = 100 nF. The source is a sine voltage v_in, and the output v_out is
across the resistor.
End with three short questions and their answers.
```

## What the agent made

- [lesson.pdf](lesson.pdf), from [lesson.md](lesson.md).
- [high-pass-circuit.svg](high-pass-circuit.svg): a circuit, from `example-circuit-op-amp`, with the capacitor of
  `symbols.md`.
- [high-pass-bode.svg](high-pass-bode.svg): a Bode plot, from `example-bode-low-pass`. The agent computed the two
  curves again from the formula of the high-pass filter, and changed the scale of the phase.
- [high-pass-phasors.svg](high-pass-phasors.svg): a phasor diagram, from `example-phasor-inductive-load`.
- [high-pass-poles.svg](high-pass-poles.svg): a pole-zero map, from `example-polezero-filter`.
