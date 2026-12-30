# Venn diagram

**Best for:** two or three sets that share something: what two tools both do, what two tests both find.

**Not for:** more than three sets: draw a comparison table. Sets that share nothing: write a list.

## Grid

- **Two circles of radius 100,** with their centres 120 apart.
- **For three sets,** put the third circle under the two others, with its centre 100 lower and between them.
- **The name of a set is above its circle,** in bold.

## How to draw each thing

| Thing | How |
| --- | --- |
| A set | A circle (`ts-part`), then the same circle again as an outline (`ts-wire`) after the shared part. |
| The shared part | A path of two arcs between the two points where the circles cross, tinted (`ts-main`). |
| The content | One or two short lines of `ts-small` text in each part. |
| The key | One sample that says what the tint means. |

## Rules that keep it true

- **Each part has content.** If a part is empty, the sets do not overlap this way: say so to the user.
- **The size of a circle means nothing.** Keep the circles equal.
- **At most three sets.**

## Order of the drawing

1. Circles.
2. The shared part.
3. The outlines of the circles again.
4. Names, content, key.

## Anti-patterns

- Four circles or more.
- Long sentences in a part.
- Circles of different sizes that suggest a quantity.

## Check list

1. Each part of the figure has a few words.
2. The text of a part stays inside this part.
3. The shared part is the only tinted one.

## Example

- `assets/example-venn-tests.svg`: two sets, what each one has alone and what they share.
  Its caption: "**Figure 1.** What simulation and hardware tests find. The two kinds of test overlap, and each one
  finds things that the other cannot."
