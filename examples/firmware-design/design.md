# Greenhouse controller

*Firmware design · Version 1.2 · A fictional project*

## Overview

The controller opens and closes the roof window of a greenhouse with a motor, from the temperature inside.
A supervisor reads the temperature and changes the limits over Modbus, on an RS-485 line. The firmware runs on a
microcontroller with 256 KB of flash memory.

## Layers

![Four layers: application, services, drivers and hardware](layers.svg)

**Figure 1.** The layers of the firmware. Each layer uses only the layers under it. White parts are our code,
gray parts are libraries, and the light gray part is the hardware.

## Files

![The folder greenhouse with src, tests, docs and Makefile](files.svg)

**Figure 2.** The files of the project. A folder is in bold. The text at the right says what a line holds.

## Flash memory

![Three regions of the flash memory: bootloader, application and settings](flash-map.svg)

**Figure 3.** The flash memory. The highest address is at the top, and the heights are not to scale. The
bootloader never changes. An update writes the application only, so the settings stay.

| Region | Start | Size | Holds |
| --- | --- | --- | --- |
| Bootloader | 0x0800 0000 | 16 KB | The code that starts or updates the application |
| Application | 0x0800 4000 | 224 KB | The firmware |
| Settings | 0x0803 C000 | 16 KB | The limits and the Modbus address |

## The window controller

![Four states in a ring: WAIT, OPEN, HOLD and CLOSE](window-states.svg)

**Figure 4.** The states of the window controller, in `src/window.c`, with the limits of the factory. It is a
Moore machine: the output is under the name of each state. A state stays as it is while its condition is false.

1. After a reset, the controller is in WAIT: the window is closed and the motor is off.
2. When the temperature *T* is above the open limit, the motor goes up, until the limit switch `top` is 1.
3. In HOLD, the window is open and the motor is off.
4. When *T* is under the close limit, the motor goes down, until the limit switch `bottom` is 1.

## Modbus

The supervisor is the client, and the controller is the server. A temperature is a whole number of tenths of a
degree: 235 is 23.5 °C.

| Register | Number | Access | Reset | Meaning |
| --- | --- | --- | --- | --- |
| Input | 1 | Read | | The temperature |
| Holding | 1 | Read and write | 280 | The open limit |
| Holding | 2 | Read and write | 240 | The close limit |

![Seven messages between the supervisor, the Modbus server and the climate control](modbus-sequence.svg)

**Figure 5.** A read, then a write. In messages 1 to 4, the supervisor reads the temperature. In messages 5 to
7, it sets the open limit to 30.0 °C, and the Modbus server answers with an echo of the request.

## Build

```sh
make          # Build the firmware
make flash    # Write it to the controller board
make test     # Run the tests on a computer
```
