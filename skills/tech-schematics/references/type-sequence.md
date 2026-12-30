# Sequence diagram

**Best for:** who says what to whom, and in which order: a driver and its device, a boot, a handshake, a
transaction through several layers.

**Not for:** the levels of the signals on the wires: draw a timing diagram. A decision with branches: draw a
flowchart.

## Grid

- **One participant every 240,** from x=120. With more than three, use 180.
- **Time goes down.** The first message is at y=120, then one message every 40.
- **A participant is a rectangle of 150 by 40** at the top, centred on its lifeline, with its name in bold.
- **Order the participants so that most arrows are short:** the one that starts on the left.

## How to draw each thing

| Thing | How |
| --- | --- |
| A lifeline | A dashed vertical line (`ts-ref`) under each participant, down to 20 under the last message. |
| A request, an event | A solid arrow (`ts-flow`) from one lifeline to another. |
| An answer | A dashed arrow: `ts-ref` with `marker-end="url(#ts-arrow)"`. |
| The text of a message | Above its arrow, centred, in `ts-small`. A few words. |
| The number of a message | A small circle at the start of the space above the arrow, 22 from the lifeline at the left. |
| The kind of a participant | A tint, with a key: for example software, the block that the document is about, a device. |
| A delay, a repeat | A text in brackets at the left of the lifelines, at the height where it happens. |

## Rules that keep it true

- **One arrow is one message, and each message has its own height.** Two arrows are never at the same y.
- **The order from top to bottom is the order in time.** Check it against the code or the description.
- **An arrow goes between two lifelines that can really talk.** If a message goes through a third participant,
  draw two arrows.
- **Use the real names:** registers, commands, functions, values. Do not invent a message to make the exchange
  look complete.

## Order of the drawing

1. Lifelines.
2. Participants.
3. Messages, from top to bottom, each with its number and its text.
4. The key: the two kinds of arrows, then the tints.

## Anti-patterns

- A text that crosses a lifeline that is not one of its two ends, when a shorter text would fit.
- An answer drawn before its request.
- More than about 12 messages: cut the exchange into phases.

## Check list

1. Each arrow starts on a lifeline and ends on another.
2. The messages are in the order of time, one for each height.
3. Each answer is dashed, and comes after its request.
4. Each text is above its arrow and names something real.

## Example

- `assets/example-sequence-flash-read.svg`: three participants and six messages, with two answers.
  Its caption: "**Figure 1.** Read of the identifier of a serial flash memory. Solid arrows are requests, dashed
  arrows are answers."
