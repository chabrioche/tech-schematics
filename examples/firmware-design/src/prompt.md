# Prompt

```text
Write the design document of the firmware of our greenhouse controller, version 1.2, in src/design.md,
then export it to a clean PDF beside the src folder.
Write it as an internal specification of our company: a title block (document GH-FW-012, version 1.2,
2026-11-12, approved, owner: the firmware team), the purpose, the key points and the revision history first,
then numbered sections, and a caption for each figure and each table.
Revision history: 1.0 on 2026-09-03, first issue. 1.1 on 2026-10-08, settings region in the flash memory.
1.2 on 2026-11-12, Modbus holding registers for the two limits. The controller opens and closes a roof window with a motor, from the temperature in
the greenhouse. A supervisor talks to it over Modbus on RS-485.
Use the tech-schematics skill for five figures, as SVG files in the same folder: the layers of the code,
the files, the flash memory, the states of the window controller, and a Modbus exchange.

Layers, from the top:
- Application: Climate control, Remote access. Our code.
- Services: Scheduler (a library), Settings store (our code), Modbus server (a library).
- Drivers: Motor, Probe, Flash, RS-485. Our code.
- Hardware: the controller board.

Files: greenhouse/ holds src/ (main.c, climate.c, window.c, modbus_map.c, drivers/), tests/ (test_window.c),
docs/ and Makefile. climate.c decides when to open and to close. window.c is the state machine.
modbus_map.c holds the registers of the supervisor. The tests run on a computer.

Flash memory, 256 KB from 0x0800 0000:
- Bootloader: 0x0800 0000, 16 KB. It starts or updates the application, and never changes.
- Application: 0x0800 4000, 224 KB.
- Settings: 0x0803 C000, 16 KB: the two limits and the Modbus address. An update does not erase them.

States of the window controller, in src/window.c. It is a Moore machine:
- WAIT, after a reset: the window is closed and the motor is off. When T > 28 °C, go to OPEN.
- OPEN: the motor goes up. When the limit switch "top" is 1, go to HOLD.
- HOLD: the window is open and the motor is off. When T < 24 °C, go to CLOSE.
- CLOSE: the motor goes down. When the limit switch "bottom" is 1, go to WAIT.
A state stays as it is while its condition is false. 28 °C and 24 °C are the limits of the factory. The gap between them is a hysteresis: explain it, and give
the transition table. The probe has a noise under 0.1 K.

Modbus: temperatures are in tenths of a degree. Input register 1 is the temperature.
Holding register 1 is the open limit (reset 280). Holding register 2 is the close limit (reset 240).
Show this exchange: the supervisor reads input register 1, the Modbus server calls get_temperature()
of the climate control, which answers 23.5 °C, and the server answers the value 235. Then the supervisor
writes 300 to holding register 1, the server calls set_open_limit(30.0), and answers with an echo
of the request.

Build: make. Flash: make flash. Tests: make test.
```

## What the agent made

- [design.pdf](../design.pdf), from [design.md](design.md).
- [layers.svg](layers.svg): layers, from `example-layers-firmware`.
- [files.svg](files.svg): a tree of files, from `example-tree-files`.
- [flash-map.svg](flash-map.svg): a memory map, from `example-memory-microcontroller`.
- [window-states.svg](window-states.svg): a state machine, from `example-state-transmitter`.
- [modbus-sequence.svg](modbus-sequence.svg): a sequence diagram, from `example-sequence-flash-read`.
