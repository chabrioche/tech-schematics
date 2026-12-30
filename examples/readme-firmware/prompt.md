# Prompt

```text
Write the README of the firmware of our greenhouse controller. It opens and closes a roof window
with a motor, from the temperature in the greenhouse.
Use the tech-schematics skill for two figures in docs/, as SVG files: the layers of the code,
and the states of the window controller.

Layers, from the top:
- Application: Climate control, Remote access. Our code.
- Services: Scheduler (a library), Settings store (our code), Modbus server (a library).
- Drivers: Motor, Probe, Flash, RS-485. Our code.
- Hardware: the controller board.

States of the window controller, in src/window.c. It is a Moore machine:
- WAIT, after a reset: the window is closed and the motor is off. When T > 28 °C, go to OPEN.
- OPEN: the motor goes up. When the limit switch "top" is 1, go to HOLD.
- HOLD: the window is open and the motor is off. When T < 24 °C, go to CLOSE.
- CLOSE: the motor goes down. When the limit switch "bottom" is 1, go to WAIT.
A state stays as it is while its condition is false.

Build: make. Flash: make flash. Tests: make test.
```

## What the agent made

- [README.md](README.md): the document.
- [docs/layers.svg](docs/layers.svg): layers, from `example-layers-firmware`.
- [docs/window-states.svg](docs/window-states.svg): a state machine, from `example-state-transmitter`.
