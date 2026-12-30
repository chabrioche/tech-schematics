# Prompt

```text
Write a short datasheet for our TH-12 temperature sensor in datasheet.md.
Use the tech-schematics skill for three figures, as SVG files beside the document:
the pinout, the CONFIG register, and the timing of the SPI bus.

Package: SOIC-8.
Pins: 1 CS (active low, chip select), 2 SCLK (serial clock), 3 MOSI (data input), 4 GND (ground),
5 MISO (data output), 6 INT (active low, alert interrupt), 7 NC (not connected), 8 VDD (supply).

CONFIG register: 8 bits, address 0x01.
- Bit 7: SRST, write only, reset 0. Write 1 to reset the sensor.
- Bits 6 and 5: reserved, reset 0.
- Bit 4: IEN, read and write, reset 0. 1 turns the INT pin on.
- Bits 3 to 2: AVG, read and write, reset 0. The number of samples in the average: 1, 4, 16 or 64.
- Bit 1: OS, read and write, reset 0. Write 1 to start one measurement.
- Bit 0: SD, read and write, reset 1. 1 is shutdown.

SPI bus: mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. Show one byte.
The data change on the falling edge of SCLK and are sampled on the rising edge.
Timing parameters:
- tc, clock period: 100 ns minimum.
- tCSS, from CS low to the first rising edge of SCLK: 20 ns minimum.
- tsu, MOSI setup before the rising edge: 10 ns minimum.
- th, MOSI hold after the rising edge: 10 ns minimum.
- tv, from the falling edge of SCLK to a valid MISO: 25 ns maximum.
```

## What the agent made

- [datasheet.md](datasheet.md): the document.
- [pinout.svg](pinout.svg): a pinout, from `example-pinout-soic8`.
- [config-register.svg](config-register.svg): a register map, from `example-register-spi-ctrl`.
- [spi-read-timing.svg](spi-read-timing.svg): a timing diagram, from `example-timing-spi`. The example is in mode 1.
  The agent moved the data changes to the falling edges for mode 0.
