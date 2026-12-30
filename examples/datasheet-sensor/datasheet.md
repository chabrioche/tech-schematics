# TH-12 digital temperature sensor

*Datasheet · Revision A · A fictional part*

## Features

- Temperature from −40 °C to +125 °C, with an accuracy of ±0.2 °C from 0 °C to 70 °C
- Resolution of 16 bits: one step is 1/128 °C
- SPI bus in mode 0, up to 10 MHz
- Alert output, open drain, with a limit that the user sets
- Supply from 1.8 V to 3.6 V, 45 µA in a measurement and 0.3 µA in shutdown
- SOIC-8 package

## Description

The TH-12 measures its own temperature and gives the result on an SPI bus. A sensor feeds a converter of
16 bits. The average of 1, 4, 16 or 64 samples goes to the TEMP register. A comparator turns the
INT pin on when the average is above the LIMIT register.

![A sensor, a converter and an average feed the registers, an SPI port and a comparator](block-diagram.svg)

**Figure 1.** Block diagram. The measurement goes from left to right, in gray. The SPI port reads and writes
the registers, and the comparator drives the INT pin.

## Pins

![The eight pins of the TH-12 in an SOIC-8 package, seen from the top](pinout.svg)

**Figure 2.** The pins of the SOIC-8 package, seen from the top. A bar above a name says that the pin is
active low.

| Pin | Name | Function |
| --- | --- | --- |
| 1 | CS | Chip select, active low |
| 2 | SCLK | Serial clock |
| 3 | MOSI | Data input |
| 4 | GND | Ground |
| 5 | MISO | Data output |
| 6 | INT | Alert interrupt, active low, open drain |
| 7 | NC | Not connected |
| 8 | VDD | Supply |

## Electrical characteristics

| Parameter | Condition | Min | Typ | Max | Unit |
| --- | --- | --- | --- | --- | --- |
| Supply voltage | | 1.8 | 3.3 | 3.6 | V |
| Supply current | In a measurement | | 45 | | µA |
| Supply current | In shutdown | | 0.3 | | µA |
| Temperature range | | −40 | | 125 | °C |
| Accuracy | 0 °C to 70 °C | −0.2 | | 0.2 | °C |
| Resolution | | | 1/128 | | °C |

## Typical application

![The TH-12 with a capacitor on its supply and a resistor on its INT output](application-circuit.svg)

**Figure 3.** Typical application. *C*<sub>1</sub> is close to the VDD pin. The INT output is open drain, so
it needs the resistor *R*<sub>1</sub> to *V*<sub>DD</sub>.

## SPI bus

A transfer starts when CS goes low and ends when it goes high. The controller sends one command byte, then
the TH-12 or the controller sends the data of the register.

![A command of one byte, then one or two bytes of data](spi-frame.svg)

**Figure 4.** The frame of a transfer. In the command, R/W is 1 for a read and 0 for a write, and Address is the
address of the register. The data are 1 byte for CONFIG and ID, and 2 bytes for TEMP and LIMIT, the most
significant byte first.

![SCLK, CS, MOSI and MISO for one byte in SPI mode 0, with five timing parameters](spi-read-timing.svg)

**Figure 5.** One byte on the bus, in mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. The data
change on the falling edge of SCLK, where the dotted lines are, and are sampled on the rising edge. MISO changes
*t*<sub>v</sub> after the falling edge. The figure shows the order of the edges and is not to scale.

| Parameter | Meaning | Min | Max | Unit |
| --- | --- | --- | --- | --- |
| *t*<sub>c</sub> | Clock period | 100 | | ns |
| *t*<sub>CSS</sub> | CS low to the first rising edge of SCLK | 20 | | ns |
| *t*<sub>su</sub> | MOSI setup before the rising edge of SCLK | 10 | | ns |
| *t*<sub>h</sub> | MOSI hold after the rising edge of SCLK | 10 | | ns |
| *t*<sub>v</sub> | Falling edge of SCLK to a valid MISO | | 25 | ns |

## Registers

| Address | Name | Size | Access | Reset | Meaning |
| --- | --- | --- | --- | --- | --- |
| 0x00 | TEMP | 16 bits | RO | 0x0000 | The temperature, signed, in steps of 1/128 °C |
| 0x01 | CONFIG | 8 bits | RW | 0x01 | See figure 6 |
| 0x02 | LIMIT | 16 bits | RW | 0x7FFF | The limit of the alert, in the format of TEMP |
| 0x03 | ID | 8 bits | RO | 0x12 | The identifier of the part |

![The CONFIG register of 8 bits at address 0x01](config-register.svg)

**Figure 6.** The CONFIG register. Bit 7 is on the left. Each bit has its own cell, and AVG is one field of two
bits.

| Bits | Field | Access | Reset | Meaning |
| --- | --- | --- | --- | --- |
| 7 | SRST | WO | 0 | Write 1 to reset the sensor |
| 6 to 5 | Reserved | | 0 | |
| 4 | IEN | RW | 0 | 1 turns the INT pin on |
| 3 to 2 | AVG | RW | 0x0 | The number of samples in the average: 1, 4, 16 or 64 |
| 1 | OS | RW | 0 | Write 1 to start one measurement |
| 0 | SD | RW | 1 | 1 is shutdown |
