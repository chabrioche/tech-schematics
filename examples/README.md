<div align="center">

<h1><img alt="Example Documents" src="../docs/images/banner-examples.svg" width="100%"></h1>

**Six fictional documents with schematics from the skill, each with its prompt**

</div>

## What is here

<table>
  <tr>
    <th width="80">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
    <th align="left">You want to</th>
    <th align="left">How it helps</th>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-document.svg" width="80"></td>
    <td><b>See a whole document</b></td>
    <td>Each example is a PDF file of two to five pages. Each kind has its style: a datasheet, an internal specification with a title block and a revision history, an internal note with a memo head, and scientific articles for the lesson and the sheets. The schematics are in their place, with a caption.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-prompt.svg" width="80"></td>
    <td><b>Copy a prompt</b></td>
    <td>The <code>src</code> folder of each example has the prompt that made the document, with every fact that the schematics use. Change the facts, and ask your agent.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="../docs/images/feature-shapes.svg" width="80"></td>
    <td><b>Reuse a schematic</b></td>
    <td>Each schematic is an SVG file in the <code>src</code> folder: 26 schematics of 26 types, in electronics, software, mathematics and physics.</td>
  </tr>
</table>

### The documents

The documents are fictional: an agent wrote each one from its prompt. Click one to open its PDF.

<table>
  <tr>
    <td align="center" width="33%"><a href="datasheet-sensor/datasheet.pdf"><img alt="The first page of the datasheet: A 16-bit temperature sensor with an SPI bus" src="datasheet-sensor/src/preview.png" width="100%"></a><br><b>Electronics</b><br><sub>Datasheet: A 16-bit temperature sensor with an SPI bus</sub></td>
    <td align="center" width="33%"><a href="firmware-design/design.pdf"><img alt="The first page of the firmware design: A thermostat with hysteresis for a greenhouse" src="firmware-design/src/preview.png" width="100%"></a><br><b>Microcontroller</b><br><sub>Firmware design: A thermostat with hysteresis for a greenhouse</sub></td>
    <td align="center" width="33%"><a href="software-design/design-note.pdf"><img alt="The first page of the design note: Reliable reminders by SMS for late loans" src="software-design/src/preview.png" width="100%"></a><br><b>Software</b><br><sub>Design note: Reliable reminders by SMS for late loans</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="lesson-high-pass/lesson.pdf"><img alt="The first page of the lesson: The first-order RC high-pass filter" src="lesson-high-pass/src/preview.png" width="100%"></a><br><b>Analog electronics</b><br><sub>Lesson: The first-order RC high-pass filter</sub></td>
    <td align="center" width="33%"><a href="maths-revision/revision-sheet.pdf"><img alt="The first page of the revision sheet: Triangles, vectors, intervals, probability" src="maths-revision/src/preview.png" width="100%"></a><br><b>Mathematics</b><br><sub>Revision sheet: Triangles, vectors, intervals, probability</sub></td>
    <td align="center" width="33%"><a href="physics-worksheet/worksheet.pdf"><img alt="The first page of the worksheet: Equilibrium, harmonic motion and lenses" src="physics-worksheet/src/preview.png" width="100%"></a><br><b>Physics</b><br><sub>Worksheet: Equilibrium, harmonic motion and lenses</sub></td>
  </tr>
</table>

| Field | Document | Prompt | Schematics |
| --- | --- | --- | --- |
| Electronics | [Datasheet: A 16-bit temperature sensor with an SPI bus](datasheet-sensor/datasheet.pdf) | [prompt.md](datasheet-sensor/src/prompt.md) | Block diagram, pinout, circuit, frame, timing diagram, register map |
| Microcontroller | [Firmware design: A thermostat with hysteresis for a greenhouse](firmware-design/design.pdf) | [prompt.md](firmware-design/src/prompt.md) | Layers, tree of files, memory map, state machine, sequence diagram |
| Software | [Design note: Reliable reminders by SMS for late loans](software-design/design-note.pdf) | [prompt.md](software-design/src/prompt.md) | Class diagram, data model, deployment diagram, git graph |
| Analog electronics | [Lesson: The first-order RC high-pass filter](lesson-high-pass/lesson.pdf) | [prompt.md](lesson-high-pass/src/prompt.md) | Circuit, Bode plot, phasor diagram, pole-zero map |
| Mathematics | [Revision sheet: Triangles, vectors, intervals, probability](maths-revision/revision-sheet.pdf) | [prompt.md](maths-revision/src/prompt.md) | Geometry figure, vector diagram, number line, probability tree |
| Physics | [Worksheet: Equilibrium, harmonic motion and lenses](physics-worksheet/worksheet.pdf) | [prompt.md](physics-worksheet/src/prompt.md) | Force diagram, waveform, ray diagram |

Each folder holds the document as a PDF file. Its `src` folder holds the rest: the prompt, the document as a
Markdown file, and each schematic as an SVG file.

## Write a good prompt

- **Say what the schematic must show,** not how to draw it. The skill chooses the type and the layout.
- **Give every fact:** names, values, pins, bits, timing. The skill does not invent one. If a fact is missing,
  the agent asks, or leaves a name without a value.
- **Say where the files go** and what the document is for.
- **For a timing diagram, give the mode:** which edge changes the data, and which edge samples it.

## Good to know

- The parts, the projects, the courses and their values are invented. They describe no real product.
- Claude wrote the six documents from these prompts, with the skill, and looked at an image of each schematic.
- The skill draws the schematics. The PDF file is the Markdown file, printed from a browser, with the equations set by KaTeX.
- A schematic is not the same at each run: an agent can choose another layout for the same prompt.

## Learn more

- [The project](../README.md): what the skill draws, and how to install it
- [The skill](../skills/tech-schematics/SKILL.md): what your agent reads first
- [Style guide](../skills/tech-schematics/references/style-guide.md): the classes, the rules, how to write a quantity

## License

[MIT](../LICENSE)

<p><img alt="" src="../docs/images/footer.svg" width="100%"></p>
