# Call stack

**Best for:** what is on the stack at one moment: the frames of the calls, the stack pointer, the free memory.

**Not for:** all the regions of the memory: draw a memory map. The order of the calls in time: draw a sequence diagram.

## Grid

- **The stack is one column, 220 wide.** A frame is 60 high.
- **High addresses are at the top.** Say in which direction the stack grows.

## How to draw each thing

| Thing | How |
| --- | --- |
| A frame | A rectangle with the name of the function in `ts-code` and what it holds under it. |
| The function that runs now | A tint (`ts-main`). |
| Free memory | A hatched rectangle (`ts-hatch`). |
| The stack pointer | An arrow (`ts-flow`) from its name to the line where the last frame ends. |
| The direction | An arrow at the right, with a few words. |

## Rules that keep it true

- **The frames are in the order of the calls.**
- **Check the direction for the processor of the user.** On most of them the stack grows to the low addresses.
- **The stack pointer is at the end of the last frame.**

## Order of the drawing

1. Frames.
2. Free memory.
3. Stack pointer and addresses.
4. Direction.
5. Key.

## Anti-patterns

- A stack that grows up with no word about it.
- Every local variable with its address.
- Two tinted frames.

## Check list

1. The frame of the first call is at the start of the stack.
2. The tinted frame touches the free memory.
3. The words "high" and "low" are on the right sides.

## Example

- `assets/example-stack-transfer.svg`: three frames, the stack pointer and the free memory.
  Its caption: "**Figure 1.** Call stack during a transfer. `main()` called `read_sensor()`, which called
  `spi_transfer()`."
