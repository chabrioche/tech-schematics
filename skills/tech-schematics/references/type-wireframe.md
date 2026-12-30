# Wireframe

**Best for:** where things are on a screen: a page of a web application, a panel of a tool, the display of a device, the front panel of an instrument.

**Not for:** how the screen looks: colours, fonts, pictures. A screen that exists: take a picture of it.

## Grid

- **Draw the screen at a simple size,** such as 600 by 340, from (40,30). Every side is on a multiple of 10.
- **Leave 10 or 20 between two zones.**

## How to draw each thing

| Thing | How |
| --- | --- |
| The screen | A frame (`ts-part`). |
| A zone of navigation | A rectangle of class `ts-tool`: a header, a menu, a toolbar. |
| A zone of content | A white rectangle, with a real example of text. |
| A picture or a chart | A rectangle with two light diagonals, and a few words that say what it is. |
| A button | A rectangle with round ends. The main button is `ts-main`. |
| A number | A small circle on the top left corner of each zone that the text explains. |

## Rules that keep it true

- **A wireframe shows where things are and what they say,** not how they look.
- **Write real words:** the real names of the menus and a real example of value. Never "lorem ipsum".
- **Explain each number** in the caption or in a list under the figure.
- **Do not invent a feature.** Draw the zones that the user describes.

## Order of the drawing

1. The frame and the zones.
2. The content of each zone.
3. Numbers.

## Anti-patterns

- Colours and icons of the real product.
- Text that is too small to read.
- Twenty numbered zones.

## Check list

1. Each zone that the user described is there.
2. Each text is a real example.
3. Each number has its explanation.

## Example

- `assets/example-wireframe-dashboard.svg`: a header, a menu, two cards and a chart, with four numbers.
  Its caption: "**Figure 1.** Wireframe of a test dashboard. (1) Header. (2) Menu. (3) Numbers of the last run. (4)
  Chart."
