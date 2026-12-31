# Timing diagram

**Best for:** a transfer on a bus (SPI, I2C, UART, APB, AXI), a clock and the signals that follow it, the timing
parameters of an interface, as in a datasheet.

**Not for:** a measured waveform, a simulation result, more than about 8 signals or 16 clock periods. For a long
transfer, draw the first and the last periods and cut the middle with two short wavy lines.

## Grid

- **Time goes from left to right,** and starts at x=160. The names of the signals end at x=140.
- **One clock period is 60.** Every clock edge is on a multiple of 10, and a delayed change is 15 after its edge.
- **One row is 80 high.** In a row, the high level is 20 above the low level.
- **The clock comes first,** then the signals that control the transfer, then the data.

## How to draw each thing

| Thing | How |
| --- | --- |
| The clock, a signal of one bit | They are ideal: an edge is vertical and takes no time. `H` draws a level, `V` draws an edge. |
| A value of a bus | The `value` symbol for one period, or a path of the same shape for a longer value. Its name is inside. |
| A value that does not matter | The same shape with the class `ts-hatch`. |
| A line that nobody drives | A line at mid level, with "Hi-Z" above it once. |
| An active edge of the clock | A dotted line (`ts-guide`) through all the rows, on each one. |
| A timing parameter | Two thin extension lines, one dimension line (`ts-dim`), and its name. |
| The time axis | One thin line with an arrow under the last row, and *t* at its end. |
| The key | One sample of the hatching and one of the dotted guide, each with what it means here. |

## Rules that keep it true

- **Say which edge is active, and draw the dotted guides on it.** A reader must see at once what changes on this
  edge and what does not.
- **A value changes just after the edge that causes it,** never at a place that looks like another edge.
  A signal that changes "on the falling edge" changes at the falling edge, not near the next rising edge.
- **A signal that comes from another device is late.** It changes after the edge, by a delay that you draw and
  name (*t*<sub>v</sub>). Two devices never change at exactly the same time.
- **A value is stable around the edge that samples it.** Draw the setup time before this edge and the hold time
  after it.
- **Name the mode or the convention in the caption:** which edge changes the data, which edge samples it, which
  bit comes first. Ask the user if the request does not say it. For SPI, ask for the mode (CPOL and CPHA).
- **Use only the timing parameters that the user or the datasheet gives.** Give their names, and their values
  only if you have them.

## Timing parameters

- A parameter is measured between two edges. Draw a thin extension line from each edge, and the dimension line
  between them, in the free space between two rows.
- If one of the two edges is far from the dimension line, draw a dashed line (`ts-ref`) from this edge.
- The name is above the dimension line, centred. If the space is under 30, put the name beside it. If it is
  under 20, draw the two arrows from the outside.
- A name is *t* with an upright index: *t*<sub>c</sub>, *t*<sub>su</sub>, *t*<sub>h</sub>, *t*<sub>v</sub>.

## Order of the drawing

1. The dashed reference lines, so that a value of a bus hides the line behind its text.
2. The names of the signals.
3. The rows, from top to bottom.
4. The dotted guides. Keep every text clear of them.
5. The timing parameters.
6. The time axis.
7. The key.

## Anti-patterns

- A data change drawn on the edge that samples it.
- Two signals from two devices that change at exactly the same x.
- A guide or a reference line through a text.
- A parameter without its two extension lines: nobody can tell what it measures.
- A slanted edge on a clock or on a signal of one bit. Signals are ideal: draw a delay as a later edge, not as a slope.

## Check list

1. Each clock edge is at the x that the grid gives, and the guides are on the active edges.
2. Each value starts after the edge that causes it, and each value of a bus has a name.
3. Each sampled value is stable from the setup time before its edge to the hold time after it.
4. Each parameter has two extension lines that start at the right edges.
5. The caption names the mode, the active edge and the bit order.

## Example

- `assets/example-timing-spi.svg`: one byte on an SPI bus in mode 1, with the guides on the rising
  edges, a delayed MISO, and five timing parameters.
  Its caption: "**Figure 1.** Transfer of one byte on an SPI bus in mode 1 (CPOL = 0, CPHA = 1), most significant
  bit first. Both data lines change after a rising edge of SCLK and are sampled on the falling edge."
