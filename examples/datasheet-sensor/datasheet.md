# TH-12 temperature sensor

The TH-12 is a digital temperature sensor with an SPI bus and an alert output, in an SOIC-8 package.

## Pins

![The eight pins of the TH-12 in an SOIC-8 package, seen from the top](pinout.svg)

**Figure 1.** The pins of the TH-12 in its SOIC-8 package, seen from the top. A bar above a name says that the
pin is active low.

| Pin | Name | Function |
| --- | --- | --- |
| 1 | CS | Chip select, active low |
| 2 | SCLK | Serial clock |
| 3 | MOSI | Data input |
| 4 | GND | Ground |
| 5 | MISO | Data output |
| 6 | INT | Alert interrupt, active low |
| 7 | NC | Not connected |
| 8 | VDD | Supply |

## CONFIG register

![The CONFIG register of 8 bits at address 0x01](config-register.svg)

**Figure 2.** The CONFIG register, at address 0x01. Bit 7 is on the left. Each bit has its own cell, and AVG is
one field of two bits.

| Bits | Field | Access | Reset | Meaning |
| --- | --- | --- | --- | --- |
| 7 | SRST | WO | 0 | Write 1 to reset the sensor |
| 6 to 5 | Reserved | | 0 | |
| 4 | IEN | RW | 0 | 1 turns the INT pin on |
| 3 to 2 | AVG | RW | 0x0 | The number of samples in the average: 1, 4, 16 or 64 |
| 1 | OS | RW | 0 | Write 1 to start one measurement |
| 0 | SD | RW | 1 | 1 is shutdown |

## SPI timing

![SCLK, CS, MOSI and MISO for one byte in SPI mode 0, with five timing parameters](spi-read-timing.svg)

**Figure 3.** One byte on the SPI bus, in mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. The data
change on the falling edge of SCLK, where the dotted lines are, and are sampled on the rising edge. MISO changes
*t*<sub>v</sub> after the falling edge.

| Parameter | Meaning | Min | Max | Unit |
| --- | --- | --- | --- | --- |
| *t*<sub>c</sub> | Clock period | 100 | | ns |
| *t*<sub>CSS</sub> | CS low to the first rising edge of SCLK | 20 | | ns |
| *t*<sub>su</sub> | MOSI setup before the rising edge of SCLK | 10 | | ns |
| *t*<sub>h</sub> | MOSI hold after the rising edge of SCLK | 10 | | ns |
| *t*<sub>v</sub> | Falling edge of SCLK to a valid MISO | | 25 | ns |

The figure shows the order of the edges. It is not to scale.
