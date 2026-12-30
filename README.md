<div align="center">

<h1><img alt="Tech Schematics" src="docs/images/banner.svg" width="100%"></h1>

**A skill for generating technical documentation using SVG assets**

</div>

## What it draws

<table>
  <tr>
    <th width="80">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</th>
    <th align="left">You want to</th>
    <th align="left">How it helps</th>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-circuit.svg" width="80"></td>
    <td><b>Draw electronics</b></td>
    <td>Circuits with IEC symbols, logic, truth tables, register and memory maps, pinouts, dimension drawings. Quantities in italics, and the equation that the schematic explains.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-timing.svg" width="80"></td>
    <td><b>Explain a system</b></td>
    <td>Its structure: blocks, layers, trees, classes, data models, networks, dependencies. Its behaviour: timing, states, flowcharts, sequences, swimlanes, cycles, pipelines, decisions. Its numbers: plots, charts, histograms, timelines, schedules. Its mathematics and physics: geometry, vectors, probabilities, forces, rays.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-files.svg" width="80"></td>
    <td><b>Put it in a document</b></td>
    <td>Each schematic is one SVG file for a README, a report or a datasheet, with its caption as text. A small tool in Python checks it, repairs it and shows it as text, so that a small model can draw it too.</td>
  </tr>
</table>

### The schematics

Each type has a complete example. Click one to open it.

**Electronics**

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-circuit-op-amp.svg"><img alt="A non-inverting amplifier with its source, its feedback divider and the equation of its gain" src="skills/tech-schematics/assets/example-circuit-op-amp.svg" width="100%"></a><br><b>Circuit</b><br><sub>Parts, wires and the equation</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-timing-spi.svg"><img alt="One byte on an SPI bus in mode 1, with five timing parameters" src="skills/tech-schematics/assets/example-timing-spi.svg" width="100%"></a><br><b>Timing diagram</b><br><sub>Signals on a clock, with their parameters</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-logic-full-adder.svg"><img alt="A full adder with five gates" src="skills/tech-schematics/assets/example-logic-full-adder.svg" width="100%"></a><br><b>Logic schematic</b><br><sub>Gates, wires and the equations</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-truth-majority.svg"><img alt="The truth table and the Karnaugh map of a majority function" src="skills/tech-schematics/assets/example-truth-majority.svg" width="100%"></a><br><b>Truth table, Karnaugh map</b><br><sub>A logic function and its groups</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-register-spi-ctrl.svg"><img alt="A control register of 16 bits with six fields" src="skills/tech-schematics/assets/example-register-spi-ctrl.svg" width="100%"></a><br><b>Register map</b><br><sub>Bit fields, access and reset values</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-memory-microcontroller.svg"><img alt="The memory map of a microcontroller with three regions" src="skills/tech-schematics/assets/example-memory-microcontroller.svg" width="100%"></a><br><b>Memory map</b><br><sub>Regions, addresses and sizes</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-pinout-soic8.svg"><img alt="The eight pins of a serial flash memory" src="skills/tech-schematics/assets/example-pinout-soic8.svg" width="100%"></a><br><b>Pinout</b><br><sub>Pins, names and functions</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-dimension-board.svg"><img alt="A board of 100 by 60 mm with four holes and its dimensions" src="skills/tech-schematics/assets/example-dimension-board.svg" width="100%"></a><br><b>Dimension drawing</b><br><sub>An outline with its sizes</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-wiring-sensor-cable.svg"><img alt="A cable of four wires between two connectors" src="skills/tech-schematics/assets/example-wiring-sensor-cable.svg" width="100%"></a><br><b>Wiring diagram</b><br><sub>Which pin goes to which pin</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-frame-serial.svg"><img alt="A frame of five fields with their sizes in bytes" src="skills/tech-schematics/assets/example-frame-serial.svg" width="100%"></a><br><b>Frame</b><br><sub>The fields of a message, in bytes</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-powertree-sensor-board.svg"><img alt="An input, two converters and three loads" src="skills/tech-schematics/assets/example-powertree-sensor-board.svg" width="100%"></a><br><b>Power tree</b><br><sub>From the input to each load</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-waveform-sine.svg"><img alt="Two periods of a sine voltage" src="skills/tech-schematics/assets/example-waveform-sine.svg" width="100%"></a><br><b>Waveform</b><br><sub>One analog signal in time</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-bode-low-pass.svg"><img alt="The gain and the phase of a low-pass filter" src="skills/tech-schematics/assets/example-bode-low-pass.svg" width="100%"></a><br><b>Bode plot</b><br><sub>Gain and phase against the frequency</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-spectrum-square-wave.svg"><img alt="The odd harmonics of a square wave" src="skills/tech-schematics/assets/example-spectrum-square-wave.svg" width="100%"></a><br><b>Spectrum</b><br><sub>The amplitude at each frequency</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-phasor-inductive-load.svg"><img alt="A voltage and a current 40 degrees behind it" src="skills/tech-schematics/assets/example-phasor-inductive-load.svg" width="100%"></a><br><b>Phasor diagram</b><br><sub>Sine quantities as arrows</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-polezero-filter.svg"><img alt="Two poles and one zero in the complex plane" src="skills/tech-schematics/assets/example-polezero-filter.svg" width="100%"></a><br><b>Pole-zero map</b><br><sub>Poles, zeros and stability</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-loadline-diode.svg"><img alt="The curve of a diode and a load line" src="skills/tech-schematics/assets/example-loadline-diode.svg" width="100%"></a><br><b>Characteristic</b><br><sub>A curve and its operating point</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-header-udp.svg"><img alt="The header of a UDP datagram" src="skills/tech-schematics/assets/example-header-udp.svg" width="100%"></a><br><b>Packet header</b><br><sub>A header in rows of 32 bits</sub></td>
  </tr>
</table>

**Structure**

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-block-pll.svg"><img alt="A phase-locked loop with a divider in its feedback path" src="skills/tech-schematics/assets/example-block-pll.svg" width="100%"></a><br><b>Block diagram</b><br><sub>Blocks, signals and feedback</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-layers-firmware.svg"><img alt="Four layers of an embedded firmware" src="skills/tech-schematics/assets/example-layers-firmware.svg" width="100%"></a><br><b>Layers</b><br><sub>A stack, from the application to the hardware</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-tree-modules.svg"><img alt="The module hierarchy of an SPI controller" src="skills/tech-schematics/assets/example-tree-modules.svg" width="100%"></a><br><b>Tree</b><br><sub>A hierarchy of modules or folders</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-class-sensors.svg"><img alt="An interface, two classes that implement it and one that uses it" src="skills/tech-schematics/assets/example-class-sensors.svg" width="100%"></a><br><b>Class diagram</b><br><sub>Classes, interfaces and relations</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-er-measurements.svg"><img alt="Three tables with two links of one to many" src="skills/tech-schematics/assets/example-er-measurements.svg" width="100%"></a><br><b>Data model</b><br><sub>Tables, columns and links</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-network-lab.svg"><img alt="A router, a switch and three machines in one network" src="skills/tech-schematics/assets/example-network-lab.svg" width="100%"></a><br><b>Network diagram</b><br><sub>Machines, links and zones</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-wireframe-dashboard.svg"><img alt="A page with a header, a menu, two cards and a chart" src="skills/tech-schematics/assets/example-wireframe-dashboard.svg" width="100%"></a><br><b>Wireframe</b><br><sub>Where things are on a screen</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-nested-shift-register.svg"><img alt="Four boxes, each inside the one before" src="skills/tech-schematics/assets/example-nested-shift-register.svg" width="100%"></a><br><b>Nested boxes</b><br><sub>Things inside other things</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-mindmap-project.svg"><img alt="A subject with four branches and their leaves" src="skills/tech-schematics/assets/example-mindmap-project.svg" width="100%"></a><br><b>Mind map</b><br><sub>The fields of a subject</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-graph-build.svg"><img alt="Seven files of a build and the arrows between them" src="skills/tech-schematics/assets/example-graph-build.svg" width="100%"></a><br><b>Dependency graph</b><br><sub>What needs what</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-tree-files.svg"><img alt="The folders and the files of a project" src="skills/tech-schematics/assets/example-tree-files.svg" width="100%"></a><br><b>File tree</b><br><sub>Folders and files</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-usecase-test-bench.svg"><img alt="Two actors and the four things they do with a test bench" src="skills/tech-schematics/assets/example-usecase-test-bench.svg" width="100%"></a><br><b>Use case diagram</b><br><sub>Who uses a system, and for what</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-venn-tests.svg"><img alt="Two circles that overlap" src="skills/tech-schematics/assets/example-venn-tests.svg" width="100%"></a><br><b>Venn diagram</b><br><sub>Sets that share something</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-pyramid-tests.svg"><img alt="A pyramid of three levels of tests" src="skills/tech-schematics/assets/example-pyramid-tests.svg" width="100%"></a><br><b>Pyramid</b><br><sub>Levels that get wider</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-matrix-buses.svg"><img alt="A table that compares three serial buses" src="skills/tech-schematics/assets/example-matrix-buses.svg" width="100%"></a><br><b>Comparison table</b><br><sub>A few things on the same criteria</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-compare-fifo.svg"><img alt="A receiver without and with a FIFO" src="skills/tech-schematics/assets/example-compare-fifo.svg" width="100%"></a><br><b>Before and after</b><br><sub>The same thing in two states</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-callout-transfer.svg"><img alt="Six lines of C code with three notes" src="skills/tech-schematics/assets/example-callout-transfer.svg" width="100%"></a><br><b>Annotated code</b><br><sub>A few lines of code with notes</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-encapsulation-tcp-ip.svg"><img alt="What four protocol layers add to a message" src="skills/tech-schematics/assets/example-encapsulation-tcp-ip.svg" width="100%"></a><br><b>Encapsulation</b><br><sub>What each layer adds</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-deployment-sensor-network.svg"><img alt="Three machines and the programs they run" src="skills/tech-schematics/assets/example-deployment-sensor-network.svg" width="100%"></a><br><b>Deployment diagram</b><br><sub>Which program runs where</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-datastructure-linked-list.svg"><img alt="A linked list of three nodes" src="skills/tech-schematics/assets/example-datastructure-linked-list.svg" width="100%"></a><br><b>Data structure</b><br><sub>Data linked in memory</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-stack-transfer.svg"><img alt="Three frames on a call stack" src="skills/tech-schematics/assets/example-stack-transfer.svg" width="100%"></a><br><b>Call stack</b><br><sub>The frames of the calls</sub></td>
  </tr>
</table>

**Behaviour**

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-state-transmitter.svg"><img alt="A state machine with three states, a loop and a return" src="skills/tech-schematics/assets/example-state-transmitter.svg" width="100%"></a><br><b>State machine</b><br><sub>States, conditions and outputs</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-flowchart-transfer.svg"><img alt="A flowchart with two actions, one decision and a loop" src="skills/tech-schematics/assets/example-flowchart-transfer.svg" width="100%"></a><br><b>Flowchart</b><br><sub>Steps, decisions and loops</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-sequence-flash-read.svg"><img alt="Six numbered messages between a processor, an SPI controller and a flash memory" src="skills/tech-schematics/assets/example-sequence-flash-read.svg" width="100%"></a><br><b>Sequence diagram</b><br><sub>Messages between parts, in order</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-swimlane-review.svg"><img alt="Four steps of a review in three lanes" src="skills/tech-schematics/assets/example-swimlane-review.svg" width="100%"></a><br><b>Swimlane diagram</b><br><sub>A process through several actors</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-cycle-test-bench.svg"><img alt="A loop of four numbered steps" src="skills/tech-schematics/assets/example-cycle-test-bench.svg" width="100%"></a><br><b>Cycle</b><br><sub>Steps that repeat</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-git-feature-branch.svg"><img alt="A feature branch of two commits, its merge and a tag" src="skills/tech-schematics/assets/example-git-feature-branch.svg" width="100%"></a><br><b>Git graph</b><br><sub>Branches, commits and merges</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-decision-bus.svg"><img alt="Two questions that lead to one of three buses" src="skills/tech-schematics/assets/example-decision-bus.svg" width="100%"></a><br><b>Decision tree</b><br><sub>A choice from a few questions</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-pipeline-release.svg"><img alt="Five stages of a release in a row" src="skills/tech-schematics/assets/example-pipeline-release.svg" width="100%"></a><br><b>Pipeline</b><br><sub>Stages in a row</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-dataflow-measurement.svg"><img alt="Data from a sensor through two processes" src="skills/tech-schematics/assets/example-dataflow-measurement.svg" width="100%"></a><br><b>Data flow diagram</b><br><sub>Where data go</sub></td>
  </tr>
</table>

**Mathematics and physics**

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-geometry-right-triangle.svg"><img alt="A right triangle with its sides and one angle" src="skills/tech-schematics/assets/example-geometry-right-triangle.svg" width="100%"></a><br><b>Geometry figure</b><br><sub>Points, sides and angles</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-numberline-interval.svg"><img alt="An interval on the number line" src="skills/tech-schematics/assets/example-numberline-interval.svg" width="100%"></a><br><b>Number line</b><br><sub>An interval, a range</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-vectors-sum.svg"><img alt="Two vectors and their sum" src="skills/tech-schematics/assets/example-vectors-sum.svg" width="100%"></a><br><b>Vector diagram</b><br><sub>Vectors with coordinates</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-probability-test.svg"><img alt="A probability tree of two events" src="skills/tech-schematics/assets/example-probability-test.svg" width="100%"></a><br><b>Probability tree</b><br><sub>Outcomes and their probabilities</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-forces-slope.svg"><img alt="A block on a slope with three forces" src="skills/tech-schematics/assets/example-forces-slope.svg" width="100%"></a><br><b>Force diagram</b><br><sub>The forces on one body</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-rays-converging-lens.svg"><img alt="Three rays through a converging lens" src="skills/tech-schematics/assets/example-rays-converging-lens.svg" width="100%"></a><br><b>Ray diagram</b><br><sub>Light through a lens</sub></td>
  </tr>
</table>

**Numbers and time**

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-plot-low-pass.svg"><img alt="The gain of a first-order low-pass filter against the frequency" src="skills/tech-schematics/assets/example-plot-low-pass.svg" width="100%"></a><br><b>Plot</b><br><sub>The curve of a formula, on its axes</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-chart-current.svg"><img alt="Four bars of the supply current in each mode" src="skills/tech-schematics/assets/example-chart-current.svg" width="100%"></a><br><b>Bar chart</b><br><sub>A few numbers to compare</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-quadrant-tasks.svg"><img alt="Four tasks placed by value and effort" src="skills/tech-schematics/assets/example-quadrant-tasks.svg" width="100%"></a><br><b>Quadrant chart</b><br><sub>Things on two axes, in four groups</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-timeline-project.svg"><img alt="Four milestones of a project on one year" src="skills/tech-schematics/assets/example-timeline-project.svg" width="100%"></a><br><b>Timeline</b><br><sub>Dates in order</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-gantt-board.svg"><img alt="Five tasks on eight weeks, with one milestone" src="skills/tech-schematics/assets/example-gantt-board.svg" width="100%"></a><br><b>Schedule</b><br><sub>Tasks with a start and an end</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-linechart-build-time.svg"><img alt="The build time of six versions and a limit" src="skills/tech-schematics/assets/example-linechart-build-time.svg" width="100%"></a><br><b>Line chart</b><br><sub>Measured values in order</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-scatter-offset.svg"><img alt="Twelve measures and a fitted line" src="skills/tech-schematics/assets/example-scatter-offset.svg" width="100%"></a><br><b>Scatter plot</b><br><sub>Measured pairs and their trend</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-histogram-output-voltage.svg"><img alt="A histogram of nine classes" src="skills/tech-schematics/assets/example-histogram-output-voltage.svg" width="100%"></a><br><b>Histogram</b><br><sub>How many values in each class</sub></td>
  </tr>
</table>

## Examples

Six fictional documents with schematics from the skill, each with the prompt that made it. Click one to open
its PDF, or see [all the examples](examples/README.md).

<table>
  <tr>
    <td align="center" width="33%"><a href="examples/datasheet-sensor/datasheet.pdf"><img alt="The first page of the datasheet: A 16-bit temperature sensor with an SPI bus" src="examples/datasheet-sensor/src/preview.png" width="100%"></a><br><b>Electronics</b><br><sub>Datasheet: A 16-bit temperature sensor with an SPI bus</sub></td>
    <td align="center" width="33%"><a href="examples/firmware-design/design.pdf"><img alt="The first page of the firmware design: A thermostat with hysteresis for a greenhouse" src="examples/firmware-design/src/preview.png" width="100%"></a><br><b>Microcontroller</b><br><sub>Firmware design: A thermostat with hysteresis for a greenhouse</sub></td>
    <td align="center" width="33%"><a href="examples/software-design/design-note.pdf"><img alt="The first page of the design note: Reliable reminders by SMS for late loans" src="examples/software-design/src/preview.png" width="100%"></a><br><b>Software</b><br><sub>Design note: Reliable reminders by SMS for late loans</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="examples/lesson-high-pass/lesson.pdf"><img alt="The first page of the lesson: The first-order RC high-pass filter" src="examples/lesson-high-pass/src/preview.png" width="100%"></a><br><b>Analog electronics</b><br><sub>Lesson: The first-order RC high-pass filter</sub></td>
    <td align="center" width="33%"><a href="examples/maths-revision/revision-sheet.pdf"><img alt="The first page of the revision sheet: Triangles, vectors, intervals, probability" src="examples/maths-revision/src/preview.png" width="100%"></a><br><b>Mathematics</b><br><sub>Revision sheet: Triangles, vectors, intervals, probability</sub></td>
    <td align="center" width="33%"><a href="examples/physics-worksheet/worksheet.pdf"><img alt="The first page of the worksheet: Equilibrium, harmonic motion and lenses" src="examples/physics-worksheet/src/preview.png" width="100%"></a><br><b>Physics</b><br><sub>Worksheet: Equilibrium, harmonic motion and lenses</sub></td>
  </tr>
</table>

## Install

With any agent, one command copies the skill into your project. It asks which agents you use:

```sh
npx skills add chabrioche/tech-schematics
```

Or install it as a plugin of your agent, to get the updates:

| Agent | Install |
| --- | --- |
| Claude Code | `/plugin install tech-schematics --marketplace chabrioche/tech-schematics` |
| Codex | `codex plugin marketplace add chabrioche/tech-schematics`<br>`codex plugin add tech-schematics@tech-schematics` |
| Copilot CLI | `copilot plugin marketplace add chabrioche/tech-schematics`<br>`copilot plugin install tech-schematics@tech-schematics` |
| Gemini CLI | `gemini extensions install https://github.com/chabrioche/tech-schematics --auto-update` |
| Mistral Vibe | `git clone https://github.com/chabrioche/tech-schematics ~/.vibe/plugins/tech-schematics` |
| OpenCode | `{ "plugins": ["github:chabrioche/tech-schematics#main"] }` in `opencode.json` |

Then start a new session. Your agent uses the skill alone when a document needs a figure. See [the install guide](docs/install.md) for Claude on the web,
Cursor and the other agents, and for how to update and remove the skill.

## Learn more

- [The skill](skills/tech-schematics/SKILL.md): what your agent reads first
- [Examples](examples/README.md): six documents made with the skill, each with its prompt
- [Install guide](docs/install.md): every agent, and how to update and remove the skill
- [The tool](skills/tech-schematics/scripts/ts.py): the commands that check, repair, compute and show a schematic
- [Style guide](skills/tech-schematics/references/style-guide.md): the classes, the rules, how to write a quantity
- [Symbols](skills/tech-schematics/references/symbols.md): every symbol and its pins
- [Contributing](CONTRIBUTING.md): the principles, the layout, and how to add a type
- [Code of conduct](CODE_OF_CONDUCT.md)

## License

[MIT](LICENSE)

<p><img alt="" src="docs/images/footer.svg" width="100%"></p>
