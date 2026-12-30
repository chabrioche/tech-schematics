<div align="center">

<h1><img alt="Tech Schematics" src="docs/images/banner.svg" width="100%"></h1>

</div>

**Give your agent a good example, and it draws a schematic that you can publish.**

`tech-schematics` is a skill for coding agents. It holds 26 diagrams that are ready to adapt, from a circuit
to a class diagram, in the style of a figure in a scientific article. Your agent copies the closest one, changes it to show your
design, and gives you an HTML file and an SVG file.

## Why

An agent that draws from an empty file places every line itself. Wires miss their pins, labels overlap, and each
schematic has its own look. The same agent adapts a good example well.

- **An example, not a blank page.** Each type of schematic has a complete example, written to be changed.
- **One style.** Thin dark lines, white boxes, two pale tints that have a meaning, a key, numbered steps: every
  schematic looks like a figure of the same paper. A dark version is one block of style away.
- **Nothing to install.** No tool, no script, no network. A schematic is one text file that opens in a browser.
- **Rules that keep it true.** Each type has its conventions and its check list: where the signal goes, which
  edge changes the data, what the agent must not invent.

> [!NOTE]
> The agent draws what you describe. It does not simulate the circuit or check the timing: check the values and
> the parameters against your design.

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
    <td>Its structure: blocks, layers, trees, classes, data models, networks. Its behaviour: timing, states, flowcharts, sequences, swimlanes, cycles. Its numbers: plots, bar charts, timelines, schedules.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-files.svg" width="80"></td>
    <td><b>Put it in a document</b></td>
    <td>Each schematic is an SVG file for a README, a report or a datasheet, and the same drawing in an HTML page with its caption.</td>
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

Then start a new session, and ask for a schematic. See [the install guide](docs/install.md) for Claude on the web,
Cursor and the other agents, and for how to update and remove the skill.

## Learn more

- [The skill](skills/tech-schematics/SKILL.md): what your agent reads first
- [Install guide](docs/install.md): every agent, and how to update and remove the skill
- [Style guide](skills/tech-schematics/references/style-guide.md): the classes, the rules, how to write a quantity
- [Symbols](skills/tech-schematics/references/symbols.md): every symbol and its pins
- [Contributing](CONTRIBUTING.md): the principles, the layout, and how to add a type
- [Code of conduct](CODE_OF_CONDUCT.md)

## License

[MIT](LICENSE)

<p><img alt="" src="docs/images/footer.svg" width="100%"></p>
