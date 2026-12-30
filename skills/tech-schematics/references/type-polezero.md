# Pole-zero map

**Best for:** the poles and the zeros of a transfer function in the complex plane, and what they say about stability.

**Not for:** the gain against the frequency: draw a Bode plot.

## Grid

- **The origin is at the right of the middle:** the poles of a stable system are at its left.
- **One unit is 50,** the same on both axes.

## How to draw each thing

| Thing | How |
| --- | --- |
| A pole | A cross of two lines (`ts-wire`), 14 wide. |
| A zero | A small circle (`ts-part`, r=7). |
| The stable region | A tinted rectangle (`ts-tool`) that ends on the imaginary axis. For a discrete system, a circle of radius 1. |
| A value | A `ts-small` text near each pole and each zero. |
| The key | One sample for a pole, one for a zero, one for the region. |

## Rules that keep it true

- **The same scale on both axes.**
- **Complex poles come in pairs:** one above the real axis and one under it.
- **Compute the poles from the transfer function.** Never place them by eye.
- **Say in the caption what the map shows:** stable or not.

## Order of the drawing

1. Stable region and light lines.
2. Axes and numbers.
3. Poles and zeros.
4. Values.
5. Key.

## Anti-patterns

- Different scales on the two axes.
- A pole on the wrong side of the imaginary axis.
- Poles with no value.

## Check list

1. Each pole is at the place of its value.
2. The pairs are symmetric about the real axis.
3. The key explains the cross and the circle.

## Example

- `assets/example-polezero-filter.svg`: two complex poles and one real zero in the left half of the plane.
  Its caption: "**Figure 1.** Poles and zero of a second-order filter. All the poles are in the left half of the
  plane: the filter is stable."
