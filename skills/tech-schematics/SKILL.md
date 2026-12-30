---
name: tech-schematics
description: Draws a clean technical or scientific diagram from a template, as a self-contained SVG file, in the style of a figure in a scientific article. Use it every time a diagram, a schematic, a figure or a chart goes into a technical document, a README, a datasheet, a report or a course. Use it also when the user does not ask for a drawing, but you write or explain something that a figure makes clearer, such as a circuit, a protocol, an architecture or a process. Use it instead of Mermaid, ASCII art or an SVG written from an empty file. Electronics, such as a circuit, a timing diagram, a logic schematic, a register map or a pinout. Structure, such as a block diagram, layers, a tree, a class diagram, a data model or a packet header. Behaviour, such as a state machine, a flowchart or a sequence diagram. Mathematics and physics, such as a geometry figure or forces. Numbers and time, such as a plot, a bar chart or a timeline. Not for a PCB layout, a simulation, a chart of a large data set, a photo or an illustration.
---

# Tech schematics

Do not start from an empty file. Copy the example of the right type, and adapt it.

A schematic is one SVG drawing. It exists in two files with the same drawing:

- `name.svg`: the drawing alone, to put in a document or a README.
- `name.html`: the same drawing in a page with its caption, to open in a browser.

No tool, no script and no network are needed. Do not add any.

## 1. Choose the type

| The user wants | Type | Read | Copy |
| --- | --- | --- | --- |
| **Electronics** | | | |
| Parts and wires: an amplifier, a filter, a supply | Circuit | [type-circuit.md](references/type-circuit.md) | `assets/example-circuit-op-amp` |
| How the supply goes from the input to each load | Power tree | [type-powertree.md](references/type-powertree.md) | `assets/example-powertree-sensor-board` |
| One analog signal in time, with its sizes | Waveform | [type-waveform.md](references/type-waveform.md) | `assets/example-waveform-sine` |
| Gain and phase against the frequency | Bode plot | [type-bode.md](references/type-bode.md) | `assets/example-bode-low-pass` |
| The amplitude at each frequency | Spectrum | [type-spectrum.md](references/type-spectrum.md) | `assets/example-spectrum-square-wave` |
| Sine quantities as arrows with angles | Phasor diagram | [type-phasor.md](references/type-phasor.md) | `assets/example-phasor-inductive-load` |
| Poles and zeros in the complex plane | Pole-zero map | [type-polezero.md](references/type-polezero.md) | `assets/example-polezero-filter` |
| The curve of a part and its operating point | Characteristic | [type-loadline.md](references/type-loadline.md) | `assets/example-loadline-diode` |
| Signals in time: a protocol, a clock and its data | Timing diagram | [type-timing.md](references/type-timing.md) | `assets/example-timing-spi` |
| Gates and flip-flops: a small logic function | Logic schematic | [type-logic.md](references/type-logic.md) | `assets/example-logic-full-adder` |
| A logic function as a table and its simplification | Truth table, Karnaugh map | [type-truth.md](references/type-truth.md) | `assets/example-truth-majority` |
| The bits of one register, with their names | Register map | [type-register.md](references/type-register.md) | `assets/example-register-spi-ctrl` |
| The fields of a frame or of a packet, in bytes | Frame | [type-frame.md](references/type-frame.md) | `assets/example-frame-serial` |
| A network header in rows of 32 bits | Packet header | [type-header.md](references/type-header.md) | `assets/example-header-udp` |
| Regions of addresses: memory, partitions, sections | Memory map | [type-memory.md](references/type-memory.md) | `assets/example-memory-microcontroller` |
| The pins of a part or of a connector | Pinout | [type-pinout.md](references/type-pinout.md) | `assets/example-pinout-soic8` |
| The wires of a cable between connectors | Wiring diagram | [type-wiring.md](references/type-wiring.md) | `assets/example-wiring-sensor-cable` |
| The outline of a part with its sizes | Dimension drawing | [type-dimension.md](references/type-dimension.md) | `assets/example-dimension-board` |
| **Structure** | | | |
| Parts of a system and their signals: a loop, a chain | Block diagram | [type-block.md](references/type-block.md) | `assets/example-block-pll` |
| A stack where each layer uses the one under it | Layers | [type-layers.md](references/type-layers.md) | `assets/example-layers-firmware` |
| What each protocol layer adds to the data | Encapsulation | [type-encapsulation.md](references/type-encapsulation.md) | `assets/example-encapsulation-tcp-ip` |
| Things inside other things | Nested boxes | [type-nested.md](references/type-nested.md) | `assets/example-nested-shift-register` |
| A hierarchy: modules, parts, or folders and files | Tree | [type-tree.md](references/type-tree.md) | `assets/example-tree-modules`, `assets/example-tree-files` |
| The fields of a subject around a centre | Mind map | [type-mindmap.md](references/type-mindmap.md) | `assets/example-mindmap-project` |
| What needs what: files, modules, tasks | Dependency graph | [type-graph.md](references/type-graph.md) | `assets/example-graph-build` |
| Classes, interfaces and their relations | Class diagram | [type-class.md](references/type-class.md) | `assets/example-class-sensors` |
| Tables or records and their links | Data model | [type-er.md](references/type-er.md) | `assets/example-er-measurements` |
| Machines and the links between them | Network diagram | [type-network.md](references/type-network.md) | `assets/example-network-lab` |
| Which program runs on which machine | Deployment diagram | [type-deployment.md](references/type-deployment.md) | `assets/example-deployment-sensor-network` |
| Data linked in memory: a list, an array, a tree | Data structure | [type-datastructure.md](references/type-datastructure.md) | `assets/example-datastructure-linked-list` |
| The frames of the calls on the stack | Call stack | [type-stack.md](references/type-stack.md) | `assets/example-stack-transfer` |
| Where things are on a screen or on a panel | Wireframe | [type-wireframe.md](references/type-wireframe.md) | `assets/example-wireframe-dashboard` |
| Who uses a system, and for what | Use case diagram | [type-usecase.md](references/type-usecase.md) | `assets/example-usecase-test-bench` |
| Two or three sets that share something | Venn diagram | [type-venn.md](references/type-venn.md) | `assets/example-venn-tests` |
| Levels that get wider | Pyramid | [type-pyramid.md](references/type-pyramid.md) | `assets/example-pyramid-tests` |
| A few things on the same criteria | Comparison table | [type-matrix.md](references/type-matrix.md) | `assets/example-matrix-buses` |
| The same thing in two states | Before and after | [type-compare.md](references/type-compare.md) | `assets/example-compare-fifo` |
| A few lines of code with notes | Annotated code | [type-callout.md](references/type-callout.md) | `assets/example-callout-transfer` |
| **Behaviour** | | | |
| States and the conditions between them | State machine | [type-state.md](references/type-state.md) | `assets/example-state-transmitter` |
| The steps of a procedure and its decisions | Flowchart | [type-flowchart.md](references/type-flowchart.md) | `assets/example-flowchart-transfer` |
| A choice that follows from a few questions | Decision tree | [type-decision.md](references/type-decision.md) | `assets/example-decision-bus` |
| Who says what to whom, in order | Sequence diagram | [type-sequence.md](references/type-sequence.md) | `assets/example-sequence-flash-read` |
| A process through several actors | Swimlane diagram | [type-swimlane.md](references/type-swimlane.md) | `assets/example-swimlane-review` |
| Steps that repeat | Cycle | [type-cycle.md](references/type-cycle.md) | `assets/example-cycle-test-bench` |
| Stages in a row, each one feeds the next | Pipeline | [type-pipeline.md](references/type-pipeline.md) | `assets/example-pipeline-release` |
| Where data come from, what changes them, where they are kept | Data flow diagram | [type-dataflow.md](references/type-dataflow.md) | `assets/example-dataflow-measurement` |
| Branches, commits and merges | Git graph | [type-git.md](references/type-git.md) | `assets/example-git-feature-branch` |
| **Mathematics and physics** | | | |
| A figure of plane geometry | Geometry figure | [type-geometry.md](references/type-geometry.md) | `assets/example-geometry-right-triangle` |
| Numbers on a line: an interval, a range | Number line | [type-numberline.md](references/type-numberline.md) | `assets/example-numberline-interval` |
| Vectors in a plane with coordinates | Vector diagram | [type-vectors.md](references/type-vectors.md) | `assets/example-vectors-sum` |
| Events that follow each other, with probabilities | Probability tree | [type-probability.md](references/type-probability.md) | `assets/example-probability-test` |
| The forces on one body | Force diagram | [type-forces.md](references/type-forces.md) | `assets/example-forces-slope` |
| Light through a lens or on a mirror | Ray diagram | [type-rays.md](references/type-rays.md) | `assets/example-rays-converging-lens` |
| **Numbers and time** | | | |
| The curve of one formula on two axes | Plot | [type-plot.md](references/type-plot.md) | `assets/example-plot-low-pass` |
| A few numbers to compare | Bar chart | [type-chart.md](references/type-chart.md) | `assets/example-chart-current` |
| A few measured values in order | Line chart | [type-linechart.md](references/type-linechart.md) | `assets/example-linechart-build-time` |
| Measured pairs of values and their trend | Scatter plot | [type-scatter.md](references/type-scatter.md) | `assets/example-scatter-offset` |
| How many values fall in each class | Histogram | [type-histogram.md](references/type-histogram.md) | `assets/example-histogram-output-voltage` |
| A few things on two axes, in four groups | Quadrant chart | [type-quadrant.md](references/type-quadrant.md) | `assets/example-quadrant-tasks` |
| Dates in order: milestones, versions | Timeline | [type-timeline.md](references/type-timeline.md) | `assets/example-timeline-project` |
| Tasks with a start and an end | Schedule | [type-gantt.md](references/type-gantt.md) | `assets/example-gantt-board` |

Types that look alike:

- Signals on wires in time are a timing diagram. Messages in order are a sequence diagram.
- A machine that waits for events is a state machine. A procedure is a flowchart. With several actors, it is a
  swimlane diagram. If it never ends, it is a cycle.
- A curve from a formula is a plot. A few numbers are a bar chart. Measured values in order are a line chart.
- Bits in a word are a register map. Bytes in a message are a frame. Rows of 32 bits are a packet header.
- Digital signals are a timing diagram. One analog signal is a waveform.
- A choice by questions is a decision tree. Outcomes with probabilities are a probability tree.
- Parts under a parent are a tree. Parts inside a parent are nested boxes. Parts that need each other are a
  dependency graph.
- Dates are a timeline. Tasks with a length are a schedule.

If no type fits, say so, and ask what the user wants to show. Do not force a request into a type.

Read the reference of the chosen type before you draw, and only this one.

## 2. Copy the example

Copy the `.svg` and the `.html` of the example into the project of the user, under a name that says what the
schematic shows. Read its comments: they say what each part draws and how to repeat it.

For a schematic that looks like no example, start from `assets/template.svg` and `assets/template.html`: they have
the style and every symbol, and no drawing.

## 3. Adapt it

Work in the `.svg` file first.

- **Keep the style block as it is.** Never put a colour, a font or a width on an element. Use the classes.
  [style-guide.md](references/style-guide.md) lists them, and says how to make a key, a number and a dark version.
- **No colour by default:** black, white and gray. If the user asks for a colour, follow "Add a colour" in the
  style guide: one line of the style block changes, and nothing else.
- **A tint has a meaning, and the key says it.** White is the default. Gray (`ts-main`) is the main kind of
  thing, light gray (`ts-tool`) is a second kind. If a tint would mean nothing, do not use it.
- **A box has a name in bold and at most one short line under it.** Number the steps with small circles, and
  explain each number in the caption.
- **Stay on the grid.** Every pin, every corner of a wire and every edge is on a multiple of 20, or as the
  reference of the type says.
- **Compute, do not draw by eye.** A curve, a point, an angle or a bar comes from its formula or its value, with
  the scale that the grid comment gives. Keep this comment true when you change the scale.
- **Use the symbols.** Place one with `<use href="#name" x="..." y="..."/>`. If the schematic needs a symbol that the
  example does not have, copy its definition from [symbols.md](references/symbols.md) into `<defs>`. Do not draw a
  new shape for a part that has a symbol.
- **Write quantities as in a publication.** A quantity is in italics, its index is upright and lower, a unit is
  upright, with a space before it: *v*<sub>in</sub>, *R*<sub>1</sub>, 10 kΩ. The examples show how.
- **Every label is horizontal, and touches no line.**
- **One schematic shows one idea.** Above the size that the reference of the type gives, make two schematics.
- **Use only what the user or the project gives:** names, values, part numbers, pins, timing. Do not invent one.
  If something is missing, ask, or leave a name without a value.
- **Update the title, the description and the size:** `<title>`, `<desc>`, `viewBox`, `width`, `height`, and the
  frame (the `ts-paper` rectangle, 1 smaller than the drawing).

Then copy the whole `<svg>` element into the `.html` file, in place of the old one, and write the caption there:
what the figure shows, then how to read it.
The two files must hold the same drawing.

## 4. Check before you deliver

Read the `.svg` file once more and check each point:

1. Every `href="#name"` has its definition in `<defs>`.
2. No element has a `style`, `fill`, `stroke` or `font` attribute. No file loads a script, a font or an image.
3. No two labels are at the same place, no label is on a line, and no text goes out of its box.
   Count about 7 for each letter at size 14, 9 in bold at size 16, and 8 in `ts-code`.
4. The schematic is true: every line ends where it must, and the check list of the type reference passes.
5. The `<svg>` in the `.html` file is the same as the `.svg` file.

If you can open an image of the result, look at it. If you cannot, say that nobody has looked at the drawing yet.

## 5. Deliver

Give the two files. Say in one or two lines what the user must check: the values that you were given, and anything
that you could not confirm.
