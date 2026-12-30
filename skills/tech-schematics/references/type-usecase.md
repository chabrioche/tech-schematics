# Use case diagram

**Best for:** who uses a system, and for what: the actors of a tool, of a bench, of a product.

**Not for:** the order of the actions: draw a sequence diagram or a swimlane diagram.

## Grid

- **The system is a frame in the centre.** One use case every 60.
- **The actors are outside the frame,** at its left and at its right.

## How to draw each thing

| Thing | How |
| --- | --- |
| The system | A gray frame (`ts-tool`) with its name in bold at the top. |
| A use case | An ellipse (`ts-part`, 200 by 44) with a few words that start with a verb. |
| An actor | A small figure: a circle for the head and one path for the body, the arms and the legs. Its name is under it. |
| A link | A thin line from an actor to the side of each use case of this actor. |

## Rules that keep it true

- **An actor is a role,** not a person: "Operator", not a name.
- **Each use case has an actor,** and each actor has a use case.
- **At most six use cases and four actors.**

## Order of the drawing

1. System.
2. Links.
3. Use cases.
4. Actors.

## Anti-patterns

- Use cases that are steps of one action.
- Links that cross when the order of the use cases can avoid it.
- An actor inside the frame.

## Check list

1. Each link ends on the side of an ellipse.
2. Each use case starts with a verb.
3. The actors are outside the frame.

## Example

- `assets/example-usecase-test-bench.svg`: two actors and four use cases.
  Its caption: "**Figure 1.** Who uses the test bench, and for what."
