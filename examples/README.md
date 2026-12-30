# Examples

Six technical documents with schematics from the skill. The documents are fictional: an agent wrote each one
from the prompt beside it. Click one to open its PDF.

<table>
  <tr>
    <td align="center" width="33%"><a href="datasheet-sensor/datasheet.pdf"><img alt="The first page of the datasheet: A temperature sensor with an SPI bus" src="datasheet-sensor/preview.png" width="100%"></a><br><b>Electronics</b><br><sub>Datasheet: A temperature sensor with an SPI bus</sub></td>
    <td align="center" width="33%"><a href="firmware-design/design.pdf"><img alt="The first page of the firmware design: The firmware of a greenhouse controller" src="firmware-design/preview.png" width="100%"></a><br><b>Microcontroller</b><br><sub>Firmware design: The firmware of a greenhouse controller</sub></td>
    <td align="center" width="33%"><a href="software-design/design-note.pdf"><img alt="The first page of the design note: Reminders by SMS for a library" src="software-design/preview.png" width="100%"></a><br><b>Software</b><br><sub>Design note: Reminders by SMS for a library</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="lesson-high-pass/lesson.pdf"><img alt="The first page of the lesson: The RC high-pass filter" src="lesson-high-pass/preview.png" width="100%"></a><br><b>Analog electronics</b><br><sub>Lesson: The RC high-pass filter</sub></td>
    <td align="center" width="33%"><a href="maths-revision/revision-sheet.pdf"><img alt="The first page of the revision sheet: Geometry, vectors, intervals, probability" src="maths-revision/preview.png" width="100%"></a><br><b>Mathematics</b><br><sub>Revision sheet: Geometry, vectors, intervals, probability</sub></td>
    <td align="center" width="33%"><a href="physics-worksheet/worksheet.pdf"><img alt="The first page of the worksheet: Forces, oscillations and lenses" src="physics-worksheet/preview.png" width="100%"></a><br><b>Physics</b><br><sub>Worksheet: Forces, oscillations and lenses</sub></td>
  </tr>
</table>

## The documents

| Field | Document | Prompt | Schematics |
| --- | --- | --- | --- |
| Electronics | [Datasheet: A temperature sensor with an SPI bus](datasheet-sensor/datasheet.pdf) | [prompt.md](datasheet-sensor/prompt.md) | Block diagram, pinout, circuit, frame, timing diagram, register map |
| Microcontroller | [Firmware design: The firmware of a greenhouse controller](firmware-design/design.pdf) | [prompt.md](firmware-design/prompt.md) | Layers, tree of files, memory map, state machine, sequence diagram |
| Software | [Design note: Reminders by SMS for a library](software-design/design-note.pdf) | [prompt.md](software-design/prompt.md) | Class diagram, data model, deployment diagram, git graph |
| Analog electronics | [Lesson: The RC high-pass filter](lesson-high-pass/lesson.pdf) | [prompt.md](lesson-high-pass/prompt.md) | Circuit, Bode plot, phasor diagram, pole-zero map |
| Mathematics | [Revision sheet: Geometry, vectors, intervals, probability](maths-revision/revision-sheet.pdf) | [prompt.md](maths-revision/prompt.md) | Geometry figure, vector diagram, number line, probability tree |
| Physics | [Worksheet: Forces, oscillations and lenses](physics-worksheet/worksheet.pdf) | [prompt.md](physics-worksheet/prompt.md) | Force diagram, waveform, ray diagram |

Each folder holds the prompt, the document as a PDF file and as a Markdown file, and each schematic as an SVG file.

## How to write a good prompt

- **Say what the schematic must show,** not how to draw it. The skill chooses the type and the layout.
- **Give every fact:** names, values, pins, bits, timing. The skill does not invent one. If a fact is missing,
  the agent asks, or leaves a name without a value.
- **Say where the files go** and what the document is for.
- **For a timing diagram, give the mode:** which edge changes the data, and which edge samples it.

## About these examples

- The parts, the projects, the courses and their values are invented. They describe no real product.
- Claude wrote the six documents from these prompts, with the skill, and looked at an image of each schematic.
- The skill draws the schematics. The PDF file is the Markdown file, printed from a browser.
- A schematic is not the same at each run: an agent can choose another layout for the same prompt.

<p><img alt="" src="../docs/images/footer.svg" width="100%"></p>
