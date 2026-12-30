# Examples

Three documents that an agent wrote with the skill. Each folder has the prompt, the document, and the schematics
as SVG files.

| Document | Prompt | Schematics |
| --- | --- | --- |
| [A datasheet](datasheet-sensor/datasheet.md) for a temperature sensor | [prompt.md](datasheet-sensor/prompt.md) | Pinout, register map, timing diagram |
| [A README](readme-firmware/README.md) for the firmware of a greenhouse controller | [prompt.md](readme-firmware/prompt.md) | Layers, state machine |
| [A lesson](lesson-high-pass/lesson.md) on the RC high-pass filter | [prompt.md](lesson-high-pass/prompt.md) | Circuit, Bode plot |

<table>
  <tr>
    <td align="center" width="33%"><a href="datasheet-sensor/datasheet.md"><img alt="One byte on an SPI bus in mode 0, with five timing parameters" src="datasheet-sensor/spi-read-timing.svg" width="100%"></a><br><b>Datasheet</b><br><sub>Three schematics from a list of facts</sub></td>
    <td align="center" width="33%"><a href="readme-firmware/README.md"><img alt="Four states of a window controller in a ring" src="readme-firmware/docs/window-states.svg" width="100%"></a><br><b>README</b><br><sub>Two schematics from a description of the code</sub></td>
    <td align="center" width="33%"><a href="lesson-high-pass/lesson.md"><img alt="The gain and the phase of a high-pass filter" src="lesson-high-pass/high-pass-bode.svg" width="100%"></a><br><b>Lesson</b><br><sub>Two schematics from two values</sub></td>
  </tr>
</table>

## How to write a good prompt

- **Say what the schematic must show,** not how to draw it. The skill chooses the type and the layout.
- **Give every fact:** names, values, pins, bits, timing. The skill does not invent one. If a fact is missing,
  the agent asks, or leaves a name without a value.
- **Say where the files go** and what the document is for.
- **For a timing diagram, give the mode:** which edge changes the data, and which edge samples it.

## About these examples

- The sensor, the controller and their values are invented for these examples. They describe no real part.
- Claude wrote the three documents from these prompts, with the skill, and looked at an image of each schematic.
- A schematic is not the same at each run: an agent can choose another layout for the same prompt.
