# Pinout

**Best for:** the pins of a part or of a connector, with their numbers, their names and their functions: a
package with two rows of pins, a header, a module.

**Not for:** a part in its circuit: draw a circuit. A package with pins on four sides and more than about 48
pins, or a grid of balls: use a table in the text.

## Grid

- **One pin every 40.** The first pin is 40 under the top of the package.
- **The package is a rectangle, 160 wide.** A pin is a line of 40 on its side.
- **The pins are numbered as on the package, seen from the top:** down the left side from pin 1, then up the
  right side. Pin 1 is at the top left.

## How to draw each thing

| Thing | How |
| --- | --- |
| The package | A rectangle (`ts-part`), a half circle at the top for the notch, and a dot beside pin 1. |
| A pin | A line (`ts-wire`) of 40. |
| Its number | Above the line, centred, in `ts-small`. |
| Its name | Inside the package, against its side. |
| Its function | Outside, at the end of the line, in `ts-small`: a few words. |
| A pin that is active low | A bar above its name: `<tspan text-decoration="overline">CS</tspan>`. |
| The view | The name of the package in bold in its centre, and "top view" under it. |

## Rules that keep it true

- **Take the numbers and the names from the datasheet or from the user, pin by pin.** Do not write a pinout from
  memory: the same part can have several, one for each package.
- **Say which package and which view** in the drawing and in the caption.
- **Draw every pin,** also the ones that are not connected: name them NC.
- **For a connector, say from which side it is seen** (the side of the cable or the side of the board).

## Order of the drawing

1. The package, its notch and its dot.
2. The pins of the left side, from the top.
3. The pins of the right side, from the top.

## Anti-patterns

- Numbers that go down on both sides, when the package counts round.
- A pinout without the name of the package.
- A name without its bar for a pin that is active low.

## Check list

1. The number of pins is the one of the package, and each has a number, a name and a function.
2. The numbers go down the left side and up the right side, or as the datasheet says.
3. Each name and each number is the one of the source that the user gave.
4. The drawing says the package and the view.

## Example

- `assets/example-pinout-soic8.svg`: a serial flash memory with eight pins, four of them active low.
  Its caption: "**Figure 1.** Pins of a serial flash memory in an SOIC-8 package, top view."
