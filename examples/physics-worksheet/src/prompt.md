# Prompt

```text
Write physics worksheet 3 with its answers in src/worksheet.md, then export it to a clean PDF
beside the src folder.
Write it as a scientific document: a summary first, numbered sections, numbered equations,
and a caption for each figure and each table.
Start each exercise from its law, with the equations.
Three exercises, each with one figure drawn with the tech-schematics skill, as SVG files in the same folder:

1. A crate of 20 kg at rest on a slope of 30 degrees. Show the weight P, the reaction N and the
   friction f. Ask for P, N, f and the friction coefficient that the crate needs.
2. A mass of 0.5 kg on a spring, let go at 5 cm from its rest position, with a period of 2 s.
   Show its position against the time on two periods. Ask for the amplitude, the period, x(t),
   the stiffness of the spring, the highest speed and the energy.
3. A converging lens with a focal length of 10 cm, and an object of 2 cm at 15 cm from it.
   Show the three rays. Ask for the place and the size of the image, and if it is real.

Take g = 9.81 m/s².
```

## What the agent made

- [worksheet.pdf](../worksheet.pdf), from [worksheet.md](worksheet.md).
- [forces-on-a-slope.svg](forces-on-a-slope.svg): a force diagram, from `example-forces-slope`. The agent computed
  the block and the arrows again for 30 degrees.
- [oscillation.svg](oscillation.svg): a waveform, from `example-waveform-sine`, as a cosine.
- [converging-lens.svg](converging-lens.svg): a ray diagram, from `example-rays-converging-lens`. The agent found
  the image again with the three rays.
