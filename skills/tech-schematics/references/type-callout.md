# Annotated code

**Best for:** a few lines of code, of a command or of a file, with notes on the lines that matter.

**Not for:** more than twelve lines: put the code in the text, in a block of code. What the code does over time: draw a flowchart.

## Grid

- **One line of code every 24.**
- **The line numbers end at x=62, the code starts at x=78,** and one level of indentation is 28.
- **The notes are in a column at the right** of the panel.

## How to draw each thing

| Thing | How |
| --- | --- |
| The panel | A gray rectangle (`ts-tool`) behind the code, and a thin line after the line numbers. |
| A line of code | One `<text class="ts-code">`. Each line has its own `x`: spaces at the start of a text are not drawn. |
| A note | A thin line from the panel to a number in a small circle, then a few words. |
| A part of a line | A thin line under this part, and the note line starts from it. |

## Rules that keep it true

- **Copy the code of the user, letter for letter.** Write `&lt;`, `&gt;` and `&amp;` for the three signs that SVG keeps for itself.
- **At most five notes.**
- **The numbers go from the top to the bottom.**
- **Repeat the notes in the caption,** for a reader who cannot see the figure.

## Order of the drawing

1. Panel.
2. Code and line numbers.
3. Notes.

## Anti-patterns

- Colours for the syntax.
- A note that says what the line already says.
- Note lines that cross.

## Check list

1. The code is the one of the user.
2. Each note is at the height of its line.
3. The longest line fits in the panel.

## Example

- `assets/example-callout-transfer.svg`: six lines of C with three notes.
  Its caption: "**Figure 1.** Transfer of one byte, in C. (1) Start the transfer. (2) Wait until the bus is free.
  (3) Read the byte that came back."
