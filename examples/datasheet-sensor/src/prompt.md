# Prompt

```text
Write a datasheet for our TH-12 temperature sensor in src/datasheet.md, then export it to a clean PDF
beside the src folder.
Write it in the style of a datasheet: a list of features and a short description first,
then numbered sections, full tables, and a caption for each figure and each table.
Use the tech-schematics skill for six figures, as SVG files in the same folder:
a block diagram, the pinout, a typical application, the frame of an SPI transfer,
the timing of the SPI bus, and the CONFIG register.

What it is: a sensor feeds a 16-bit ADC. An average of 1, 4, 16 or 64 samples goes to the registers.
An SPI port (mode 0) reads and writes the registers. A comparator compares the average with the
limit from the registers and drives the INT pin.

Characteristics: supply 1.8 V to 3.6 V (3.3 V typical). 45 µA in a measurement, 0.3 µA in shutdown.
Range -40 °C to +125 °C. Accuracy ±0.2 °C from 0 °C to 70 °C. One step is 1/128 °C. SPI up to 10 MHz.
One sample has a noise of 40 mK r.m.s. and takes 2 ms. Give the noise and the time of a measurement
for each average, with the equation.

Package: SOIC-8.
Pins: 1 CS (active low, chip select), 2 SCLK (serial clock), 3 MOSI (data input), 4 GND (ground),
5 MISO (data output), 6 INT (active low, open drain, alert interrupt), 7 NC (not connected), 8 VDD (supply).

Typical application: U1 is the TH-12. C1 = 100 nF from VDD to ground. R1 = 10 kΩ from VDD to INT.
CS, SCLK and MOSI come from the controller. INT and MISO go to the controller.
The INT line has a capacitance C_L = 20 pF: give the time constant of its rise.

SPI frame: a command of 1 byte, then 1 or 2 bytes of data. In the command, bit 7 is R/W (1 = read)
and bits 6 to 0 are the address. The data are 1 byte for CONFIG and ID, 2 bytes for TEMP and LIMIT,
the most significant byte first.

SPI timing: mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. Show one byte.
The data change on the falling edge of SCLK and are sampled on the rising edge.
- tc, clock period: 100 ns minimum.
- tCSS, from CS low to the first rising edge of SCLK: 20 ns minimum.
- tsu, MOSI setup before the rising edge: 10 ns minimum.
- th, MOSI hold after the rising edge: 10 ns minimum.
- tv, from the falling edge of SCLK to a valid MISO: 25 ns maximum.

Registers:
- 0x00 TEMP, 16 bits, read only, reset 0x0000: the temperature, signed, in steps of 1/128 °C.
- 0x01 CONFIG, 8 bits, read and write, reset 0x01.
- 0x02 LIMIT, 16 bits, read and write, reset 0x7FFF: the limit of the alert.
- 0x03 ID, 8 bits, read only, reset 0x12: the identifier of the part.

CONFIG register:
- Bit 7: SRST, write only, reset 0. Write 1 to reset the sensor.
- Bits 6 and 5: reserved, reset 0.
- Bit 4: IEN, read and write, reset 0. 1 turns the INT pin on.
- Bits 3 to 2: AVG, read and write, reset 0. The number of samples in the average: 1, 4, 16 or 64.
- Bit 1: OS, read and write, reset 0. Write 1 to start one measurement.
- Bit 0: SD, read and write, reset 1. 1 is shutdown.
```

## What the agent made

- [datasheet.pdf](../datasheet.pdf), from [datasheet.md](datasheet.md).
- [block-diagram.svg](block-diagram.svg): a block diagram, from `example-block-pll`.
- [pinout.svg](pinout.svg): a pinout, from `example-pinout-soic8`.
- [application-circuit.svg](application-circuit.svg): a circuit, from `example-circuit-op-amp`.
- [spi-frame.svg](spi-frame.svg): a frame, from `example-frame-serial`, with the first byte in detail.
- [spi-read-timing.svg](spi-read-timing.svg): a timing diagram, from `example-timing-spi`. The example is in mode 1.
  The agent moved the data changes to the falling edges for mode 0.
- [config-register.svg](config-register.svg): a register map, from `example-register-spi-ctrl`.
