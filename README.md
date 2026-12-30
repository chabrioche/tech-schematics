<h1><img alt="Tech Schematics" src="docs/images/banner.svg" width="100%"></h1>

<a href="https://github.com/chabrioche/tech-schematics/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/chabrioche/tech-schematics/actions/workflows/ci.yml/badge.svg?branch=main" height="26"></a>
<a href="https://agentskills.io"><img alt="An Agent Skill" src="docs/images/badges/agent-skill.svg" height="26"></a>
<img alt="Output: HTML and SVG" src="docs/images/badges/output.svg" height="26">
<img alt="Needs nothing to install" src="docs/images/badges/needs.svg" height="26">
<a href="LICENSE"><img alt="License: MIT" src="docs/images/badges/license.svg" height="26"></a>

**Give your agent a good example, and it draws a schematic that you can publish.**

`tech-schematics` is a skill for coding agents. It holds schematics that are ready to adapt: a circuit, a timing
diagram, in the style of a scientific publication. Your agent copies the closest one, changes it to show your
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
    <td>Parts and wires on a grid, with IEC symbols: resistor, capacitor, inductor, diode, op-amp, sources, ground. Voltages, currents and the equation that the schematic explains.</td>
  </tr>
  <tr>
    <td width="80"><img alt="" src="docs/images/feature-timing.svg" width="80"></td>
    <td><b>Show a protocol</b></td>
    <td>A clock, its signals and its buses, as in a datasheet: guides on the active edges, values that do not matter, lines that nobody drives, and timing parameters with their dimension lines.</td>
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
    <td align="center" width="50%"><a href="skills/tech-schematics/assets/example-circuit-op-amp.svg"><img alt="A non-inverting amplifier with its source, its feedback divider and the equation of its gain" src="skills/tech-schematics/assets/example-circuit-op-amp.svg" width="100%"></a><br><b>Circuit</b><br><sub>Parts, wires and the equation</sub></td>
    <td align="center" width="50%"><a href="skills/tech-schematics/assets/example-timing-spi.svg"><img alt="One byte on an SPI bus in mode 1, with five timing parameters" src="skills/tech-schematics/assets/example-timing-spi.svg" width="100%"></a><br><b>Timing diagram</b><br><sub>Signals on a clock, with their parameters</sub></td>
  </tr>
</table>

## Install

The skill is the folder [`skills/tech-schematics`](skills/tech-schematics). It follows the
[Agent Skills](https://agentskills.io) format, so any agent that reads skills can use it. Copy the folder where
your agent looks for skills:

```sh
git clone https://github.com/chabrioche/tech-schematics.git
cp -r tech-schematics/skills/tech-schematics <your-project>/.claude/skills/      # Claude Code
cp -r tech-schematics/skills/tech-schematics <your-project>/.opencode/skills/    # OpenCode
```

For another agent, see where it reads its skills.

## Learn more

- [The skill](skills/tech-schematics/SKILL.md): what your agent reads first
- [Style guide](skills/tech-schematics/references/style-guide.md): the classes, the rules, how to write a quantity
- [Symbols](skills/tech-schematics/references/symbols.md): every symbol and its pins
- [Contributing](CONTRIBUTING.md): the principles, the layout, and how to add a type
- [Code of conduct](CODE_OF_CONDUCT.md)

## License

[MIT](LICENSE)

<p><img alt="" src="docs/images/footer.svg" width="100%"></p>
