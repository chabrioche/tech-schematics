# Class diagram

**Best for:** the classes, the interfaces or the structures of a library and how they depend on each other.

**Not for:** an order of calls: draw a sequence diagram. Tables of a database: draw a data model. More than about 8 classes: show one part of the design.

## Grid

- **A class is 200 wide.** Its name is in a band of 30, or 40 with a word such as «interface» above the name.
- **One line of 20 for each attribute, then a thin line, then one line of 20 for each method.**
- **A parent or an interface is above the classes that depend on it.** Leave 70 between two rows of classes.

## How to draw each thing

| Thing | How |
| --- | --- |
| A class | A rectangle (`ts-part`), and a band at its top (`ts-tool`) with its name in bold. |
| An interface, an abstract class | The band is `ts-main`, and «interface» is above the name in `ts-small`. |
| An attribute, a method | A line in `ts-small`: `+ name(): type` if public, `− name: type` if private. Write − as `&#8722;`. |
| Inherits, implements | A line from the child to the parent, with an empty triangle at the parent. Solid for inherits, dashed (`ts-ref`) for implements. |
| Uses | An arrow (`ts-flow`) from the class that uses to the class that is used, with the number of objects near its end: 1, 0..1, 1..*. |

## Rules that keep it true

- **Show only the members that explain the design.** A class with 30 methods has 3 or 4 in the drawing.
- **Take the names, the types and the relations from the code.** Do not invent a method.
- **The triangle is at the parent, the arrow head is at the class that is used.**
- **Say the language if the types depend on it.**

## Order of the drawing

1. Relations.
2. Classes, from the top.
3. The key.

## Anti-patterns

- Every member of every class.
- A relation without its kind: a plain line says nothing.
- Two classes joined by two lines that say the same thing.

## Check list

1. Each relation has the right end at the right class.
2. Each name and each type is in the code.
3. The key explains each kind of line and each tint.

## Example

- `assets/example-class-sensors.svg`: an interface, two classes that implement it and one class that uses it.
  Its caption: "**Figure 1.** Classes of a sensor library. The logger reads any sensor through the interface."
