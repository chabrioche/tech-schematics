<div align="center">

<h1><img alt="Tech Schematics" src="docs/images/banner.svg" width="100%"></h1>

</div>

**Give your agent a good example, and it draws a schematic that you can publish.**

`tech-schematics` is a skill for coding agents. It holds ten schematics that are ready to adapt, from a circuit
to a state machine, in the style of a scientific publication. Your agent copies the closest one, changes it to show your
design, and gives you an HTML file and an SVG file.

## Why

An agent that draws from an empty file places every line itself. Wires miss their pins, labels overlap, and each
schematic has its own look. The same agent adapts a good example well.

- **An example, not a blank page.** Each type of schematic has a complete example, written to be changed.
- **One style.** A serif font, thin black lines, quantities in italics: every schematic looks like a figure of the
  same paper.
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
    <td><b>Draw a circuit</b></td>
    <td>Parts and wires on a grid, with IEC symbols: resistor, capacitor, op-amp, sources, logic gates. Voltages, currents and the equation that the schematic explains. Also block diagrams, pinouts and plots.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-timing.svg" width="80"></td>
    <td><b>Show a protocol</b></td>
    <td>A clock, its signals and its buses, as in a datasheet: guides on the active edges and timing parameters with their dimension lines. Or the messages between the parts, in a sequence diagram.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-files.svg" width="80"></td>
    <td><b>Put it in a document</b></td>
    <td>Each schematic is an SVG file for a README, a report or a datasheet, and the same drawing in an HTML page with its caption.</td>
  </tr>
</table>

### The schematics

Each type has a complete example. Click one to open it.

<table>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-circuit-op-amp.svg"><img alt="A non-inverting amplifier with its source, its feedback divider and the equation of its gain" src="skills/tech-schematics/assets/example-circuit-op-amp.svg" width="100%"></a><br><b>Circuit</b><br><sub>Parts, wires and the equation</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-timing-spi.svg"><img alt="One byte on an SPI bus in mode 1, with five timing parameters" src="skills/tech-schematics/assets/example-timing-spi.svg" width="100%"></a><br><b>Timing diagram</b><br><sub>Signals on a clock, with their parameters</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-register-spi-ctrl.svg"><img alt="A control register of 16 bits with six fields" src="skills/tech-schematics/assets/example-register-spi-ctrl.svg" width="100%"></a><br><b>Register map</b><br><sub>Bit fields, access and reset values</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-logic-full-adder.svg"><img alt="A full adder with five gates" src="skills/tech-schematics/assets/example-logic-full-adder.svg" width="100%"></a><br><b>Logic schematic</b><br><sub>Gates, wires and the equations</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-state-transmitter.svg"><img alt="A state machine with three states, a loop and a return" src="skills/tech-schematics/assets/example-state-transmitter.svg" width="100%"></a><br><b>State machine</b><br><sub>States, conditions and outputs</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-block-pll.svg"><img alt="A phase-locked loop with a divider in its feedback path" src="skills/tech-schematics/assets/example-block-pll.svg" width="100%"></a><br><b>Block diagram</b><br><sub>Blocks, signals and feedback</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-sequence-flash-read.svg"><img alt="Six messages between a processor, an SPI controller and a flash memory" src="skills/tech-schematics/assets/example-sequence-flash-read.svg" width="100%"></a><br><b>Sequence diagram</b><br><sub>Messages between parts, in order</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-flowchart-transfer.svg"><img alt="A flowchart with two actions, one decision and a loop" src="skills/tech-schematics/assets/example-flowchart-transfer.svg" width="100%"></a><br><b>Flowchart</b><br><sub>Steps, decisions and loops</sub></td>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-pinout-soic8.svg"><img alt="The eight pins of a serial flash memory" src="skills/tech-schematics/assets/example-pinout-soic8.svg" width="100%"></a><br><b>Pinout</b><br><sub>Pins, names and functions</sub></td>
  </tr>
  <tr>
    <td align="center" width="33%"><a href="skills/tech-schematics/assets/example-plot-low-pass.svg"><img alt="The gain of a first-order low-pass filter against the frequency" src="skills/tech-schematics/assets/example-plot-low-pass.svg" width="100%"></a><br><b>Plot</b><br><sub>The curve of a formula, on its axes</sub></td>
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
