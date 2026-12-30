# Greenhouse controller

The firmware of a controller that opens and closes the roof window of a greenhouse with a motor, from the
temperature inside.

## Layers

![Four layers: application, services, drivers and hardware](docs/layers.svg)

**Figure 1.** The layers of the firmware. Each layer uses only the layers under it. White parts are our code,
gray parts are libraries, and the light gray part is the hardware.

## The window controller

![Four states in a ring: WAIT, OPEN, HOLD and CLOSE](docs/window-states.svg)

**Figure 2.** The states of the window controller, in `src/window.c`. It is a Moore machine: the output is
under the name of each state. A state stays as it is while its condition is false.

1. After a reset, the controller is in WAIT: the window is closed and the motor is off.
2. When the temperature *T* is above 28 °C, the motor goes up, until the limit switch `top` is 1.
3. In HOLD, the window is open and the motor is off.
4. When *T* is under 24 °C, the motor goes down, until the limit switch `bottom` is 1.

## Build

```sh
make          # Build the firmware
make flash    # Write it to the controller board
make test     # Run the tests
```
