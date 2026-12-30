# TH-12: a 16-bit digital temperature sensor with an SPI bus

*Datasheet · Revision A · A fictional part*

**Features**

- Range from −40 °C to +125 °C
- Accuracy of ±0.2 °C from 0 °C to 70 °C
- Signed word of 16 bits, one step is 1/128 °C
- Average of 1, 4, 16 or 64 samples: noise from 40 mK to 5 mK r.m.s.
- SPI bus in mode 0, up to 10 MHz
- Alert output INT, open drain, with a limit register
- Supply from 1.8 V to 3.6 V
- 45 µA in a measurement, 0.3 µA in shutdown
- Package SOIC-8

**Description**

The TH-12 measures its own temperature from −40 °C to +125 °C and gives it as a signed word of
16 bits, in steps of 1/128 °C, on an SPI bus in mode 0. An average of 1 to 64 samples lowers the noise from
40 mK to 5 mK r.m.s. An open-drain output signals a temperature above a limit. The part needs 45 µA in a
measurement and 0.3 µA in shutdown, from 1.8 V to 3.6 V.

## 1. Description

A sensor feeds a converter of 16 bits (figure 1). The average of $N$ samples goes to the TEMP register, and a
comparator turns the INT pin on when this average is above the LIMIT register. The temperature follows from
the signed value $D$ of the TEMP register:

$$T = \frac{D}{128}\ \text{°C} \tag{1}$$

For example, $D$ = 0x0BC0 = 3008 gives $T$ = 23.5 °C, and $D$ = 0xF600 = −2560 gives $T$ = −20 °C.

![A sensor, a converter and an average feed the registers, an SPI port and a comparator](block-diagram.svg)

**Figure 1.** Block diagram. The measurement goes from left to right, in gray. The SPI port reads and writes
the registers, and the comparator drives the INT pin.

## 2. Pins

![The eight pins of the TH-12 in an SOIC-8 package, seen from the top](pinout.svg)

**Figure 2.** The pins of the SOIC-8 package, seen from the top. A bar above a name says that the pin is
active low.

**Table 1.** Function of each pin.

| Pin | Name | Type | Function |
| --- | --- | --- | --- |
| 1 | CS | Input | Chip select, active low |
| 2 | SCLK | Input | Serial clock |
| 3 | MOSI | Input | Data input |
| 4 | GND | Supply | Ground |
| 5 | MISO | Output | Data output, high impedance when CS is high |
| 6 | INT | Output | Alert interrupt, active low, open drain |
| 7 | NC | | Not connected |
| 8 | VDD | Supply | Supply |

## 3. Electrical characteristics

**Table 2.** Characteristics at $V_\text{DD}$ = 3.3 V and 25 °C, unless a condition says otherwise.

| Parameter | Symbol | Condition | Min | Typ | Max | Unit |
| --- | --- | --- | --- | --- | --- | --- |
| Supply voltage | $V_\text{DD}$ | | 1.8 | 3.3 | 3.6 | V |
| Supply current | $I_\text{DD}$ | In a measurement | | 45 | | µA |
| Supply current | $I_\text{SD}$ | In shutdown | | 0.3 | | µA |
| Temperature range | $T$ | | −40 | | 125 | °C |
| Accuracy | | 0 °C to 70 °C | −0.2 | | 0.2 | °C |
| Resolution | | | | 1/128 | | °C |
| Noise of one sample | $\sigma_1$ | r.m.s. | | 40 | | mK |
| Time of one sample | $t_1$ | | | 2 | | ms |

The samples of one measurement are independent, so the average of $N$ samples has the noise and the time

$$\sigma_N = \frac{\sigma_1}{\sqrt{N}}, \qquad t_N = N\,t_1 \tag{2}$$

**Table 3.** Noise and time of a measurement for each value of the AVG field, from equation (2).

| AVG | $N$ | $\sigma_N$ (mK) | $t_N$ (ms) |
| --- | --- | --- | --- |
| 0 | 1 | 40 | 2 |
| 1 | 4 | 20 | 8 |
| 2 | 16 | 10 | 32 |
| 3 | 64 | 5 | 128 |

## 4. Typical application

![The TH-12 with a capacitor on its supply and a resistor on its INT output](application-circuit.svg)

**Figure 3.** Typical application. $C_1$ is close to the VDD pin. The INT output is open drain, so it needs
the resistor $R_1$ to $V_\text{DD}$.

When the alert ends, $R_1$ charges the capacitance $C_\text{L}$ of the INT line. The line rises with the time
constant

$$\tau = R_1 C_\text{L} \tag{3}$$

With $R_1$ = 10 kΩ and $C_\text{L}$ = 20 pF, $\tau$ = 200 ns.

## 5. SPI bus

A transfer starts when CS goes low and ends when it goes high. The controller sends one command byte, then
the TH-12 or the controller sends the data of the register (figure 4).

![A command of one byte, then one or two bytes of data](spi-frame.svg)

**Figure 4.** The frame of a transfer. In the command, R/W is 1 for a read and 0 for a write, and Address is the
address of the register. The data are 1 byte for CONFIG and ID, and 2 bytes for TEMP and LIMIT, the most
significant byte first.

![SCLK, CS, MOSI and MISO for one byte in SPI mode 0, with five timing parameters](spi-read-timing.svg)

**Figure 5.** One byte on the bus, in mode 0 (CPOL = 0, CPHA = 0), the most significant bit first. The data
change on the falling edge of SCLK, where the dotted lines are, and are sampled on the rising edge. MISO changes
$t_\text{v}$ after the falling edge. The figure shows the order of the edges and is not to scale.

**Table 4.** Timing of the bus. The parameters are those of figure 5.

| Symbol | Parameter | Min | Max | Unit |
| --- | --- | --- | --- | --- |
| $t_\text{c}$ | Clock period | 100 | | ns |
| $t_\text{CSS}$ | CS low to the first rising edge of SCLK | 20 | | ns |
| $t_\text{su}$ | MOSI setup before the rising edge of SCLK | 10 | | ns |
| $t_\text{h}$ | MOSI hold after the rising edge of SCLK | 10 | | ns |
| $t_\text{v}$ | Falling edge of SCLK to a valid MISO | | 25 | ns |

The highest clock frequency is $f_\text{max} = 1 / t_\text{c}$ = 10 MHz. With a clock of equal halves, MISO is
valid $t_\text{c}/2 - t_\text{v}$ = 25 ns before the rising edge that samples it.

## 6. Registers

**Table 5.** The registers.

| Address | Name | Size | Access | Reset | Content |
| --- | --- | --- | --- | --- | --- |
| 0x00 | TEMP | 16 bits | RO | 0x0000 | The temperature $D$ of equation (1), signed |
| 0x01 | CONFIG | 8 bits | RW | 0x01 | See figure 6 and table 6 |
| 0x02 | LIMIT | 16 bits | RW | 0x7FFF | The limit of the alert, in the format of TEMP |
| 0x03 | ID | 8 bits | RO | 0x12 | The identifier of the part |

![The CONFIG register of 8 bits at address 0x01](config-register.svg)

**Figure 6.** The CONFIG register. Bit 7 is on the left. Each bit has its own cell, and AVG is one field of two
bits.

**Table 6.** Fields of the CONFIG register.

| Bits | Field | Access | Reset | Meaning |
| --- | --- | --- | --- | --- |
| 7 | SRST | WO | 0 | Write 1 to reset the sensor |
| 6 to 5 | Reserved | | 0 | |
| 4 | IEN | RW | 0 | 1 turns the INT pin on |
| 3 to 2 | AVG | RW | 0x0 | The number of samples is $N = 4^\text{AVG}$: see table 3 |
| 1 | OS | RW | 0 | Write 1 to start one measurement |
| 0 | SD | RW | 1 | 1 is shutdown |
