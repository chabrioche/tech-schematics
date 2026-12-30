# Data flow diagram

**Best for:** where data come from, what changes them and where they are kept: a measurement chain, a pipeline of data.

**Not for:** the order of the steps and the decisions: draw a flowchart. Signals of a control loop: draw a block diagram.

## Grid

- **The flow goes from left to right on one row.**
- **The things outside the system are at the two ends.**
- **A store is under the process that uses it.**

## How to draw each thing

| Thing | How |
| --- | --- |
| An outside thing | A rectangle (`ts-tool`): it gives data to the system or takes data from it. |
| A process | A box with round ends (`ts-main`) and a verb. |
| A store | Two horizontal lines, open at the sides, with a name between them. |
| A flow | An arrow (`ts-flow`) with the name of the data above it. |

## Rules that keep it true

- **An arrow is data, and its name is a noun.**
- **A process has data in and data out.**
- **Data do not go from a store to a store,** nor from an outside thing to a store: a process is between them.
- **No decision and no loop:** this is not a flowchart.

## Order of the drawing

1. Flows and their names.
2. Outside things.
3. Processes.
4. Stores.
5. Key.

## Anti-patterns

- An arrow with a verb.
- A process with no output.
- Diamonds.

## Check list

1. Each arrow has a name.
2. Each process has an arrow in and an arrow out.
3. Each store is linked to a process.

## Example

- `assets/example-dataflow-measurement.svg`: two outside things, two processes and one store.
  Its caption: "**Figure 1.** Data flow of a measurement. An arrow is data, not an order of steps."
