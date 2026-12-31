# Symbols

Every symbol is a definition to copy into the `<defs>` of the schematic, then to place with `<use>`.
`assets/template.svg` has all of them. `assets/symbols.svg` shows them.

The circuit symbols follow IEC 60617: a resistor is a rectangle, and a logic gate is a rectangle with its
function inside. The multiplexer is the exception: it has the trapezoid that RTL schematics use.

## How to place a symbol

A symbol is drawn from its first pin, at (0,0), or from its centre. All its pins are on the grid of 20.

```svg
<use href="#resistor" x="300" y="240"/>                              <!-- pins at (300,240) and (380,240) -->
<use href="#resistor" transform="translate(240 240) rotate(90)"/>    <!-- pins at (240,240) and (240,320) -->
<use href="#opamp" transform="translate(280 160) scale(1 -1)"/>      <!-- mirrored: the - input is above -->
```

- `rotate(90)` turns the symbol a quarter turn clockwise, around its first pin.
- To turn or mirror a symbol, use `transform` with `translate`, not `x` and `y`.
- Draw the wires first, then the parts, then the junctions and the terminals.

## The list

| `href` | Symbol | Pins |
| --- | --- | --- |
| `#resistor` | Resistor | (0,0) and (80,0) |
| `#capacitor` | Capacitor | (0,0) and (40,0) |
| `#inductor` | Inductor | (0,0) and (80,0) |
| `#diode` | Diode | anode (0,0), cathode (40,0) |
| `#opamp` | Op-amp | + input (0,20), − input (0,60), output (80,40), supplies (40,20) and (40,60) |
| `#source-ac` | Voltage source, alternating | (0,−20) and (0,20), from its centre |
| `#source-dc` | Voltage source, direct | + (0,−20), − (0,20), from its centre |
| `#ground` | Ground | (0,0) |
| `#supply` | Supply rail | (0,0), the bar is 20 above |
| `#junction` | Junction of wires | its centre |
| `#terminal` | Input or output of the schematic | its centre |
| `#current` | Direction of a current | its tip, it points to the right |
| `#gate` | Logic gate, a rectangle of 40 by 80 | inputs (0,20) and (0,60), output (40,40), from its top left corner |
| `#bubble` | Negation of a pin | the pin that it inverts |
| `#dff` | D flip-flop | D (0,20), clock (0,60), Q (60,20), inverted Q (60,60) |
| `#dffr` | D flip-flop with a reset | D (0,20), clock (0,60), Q (60,20), reset (20,80) |
| `#dffre` | D flip-flop with an enable and a reset | D (0,20), enable (0,40), clock (0,60), Q (60,20), reset (20,80) |
| `#latch` | D latch | D (0,20), enable (0,60), Q (60,20) |
| `#mux` | Multiplexer with two inputs | input 0 (0,20), input 1 (0,60), output (40,40), select (20,80) |
| `#value` | One value of a bus, 60 wide | x is its start, y is the high level |
| `#ts-arrow` | Arrow head, used by `ts-dim` | a marker, not placed with `<use>` |
| `#ts-hatch` | Hatching, used by `ts-hatch` | a pattern, not placed with `<use>` |

## The definitions

### resistor

```svg
<!-- Resistor: pins at (0,0) and (80,0) -->
<g id="resistor">
  <path class="ts-wire" d="M0,0 H20 M60,0 H80"/>
  <rect class="ts-part" x="20" y="-8" width="40" height="16"/>
</g>
```

### capacitor

```svg
<!-- Capacitor: pins at (0,0) and (40,0) -->
<g id="capacitor">
  <path class="ts-wire" d="M0,0 H17 M23,0 H40 M17,-12 V12 M23,-12 V12"/>
</g>
```

### inductor

```svg
<!-- Inductor: pins at (0,0) and (80,0) -->
<g id="inductor">
  <path class="ts-wire" d="M0,0 H20 a5,5 0 0 1 10,0 a5,5 0 0 1 10,0 a5,5 0 0 1 10,0 a5,5 0 0 1 10,0 H80"/>
</g>
```

### diode

```svg
<!-- Diode: anode at (0,0), cathode at (40,0) -->
<g id="diode">
  <path class="ts-wire" d="M0,0 H12 M28,0 H40 M28,-8 V8"/>
  <path class="ts-part" d="M12,-8 V8 L28,0 Z"/>
</g>
```

### opamp

```svg
<!-- Op-amp: + input at (0,20), - input at (0,60), output at (80,40),
     supply pins at (40,20) and (40,60) -->
<g id="opamp">
  <path class="ts-part" d="M0,0 V80 L80,40 Z"/>
  <path class="ts-thin" d="M9,20 H17 M13,16 V24 M9,60 H17"/>
</g>
```

### source-ac

```svg
<!-- Voltage source, alternating: the centre is at (0,0), the pins are at (0,-20) and (0,20) -->
<g id="source-ac">
  <circle class="ts-part" r="20"/>
  <path class="ts-thin" d="M-10,0 q5,-12 10,0 t10,0"/>
</g>
```

### source-dc

```svg
<!-- Voltage source, direct: the centre is at (0,0), the + pin is at (0,-20), the - pin is at (0,20) -->
<g id="source-dc">
  <circle class="ts-part" r="20"/>
  <path class="ts-thin" d="M-4,-9 H4 M0,-13 V-5 M-4,9 H4"/>
</g>
```

### ground

```svg
<!-- Ground: pin at (0,0) -->
<g id="ground">
  <path class="ts-wire" d="M0,0 V10 M-12,10 H12 M-7,15 H7 M-2,20 H2"/>
</g>
```

### supply

```svg
<!-- Supply rail: pin at (0,0), the bar is above it -->
<g id="supply">
  <path class="ts-wire" d="M0,0 V-20 M-10,-20 H10"/>
</g>
```

### junction

```svg
<!-- Junction of wires -->
<circle id="junction" class="ts-dot" r="3"/>
```

### terminal

```svg
<!-- Terminal: an input or an output of the schematic -->
<circle id="terminal" class="ts-part" r="3.5"/>
```

### current

```svg
<!-- Direction of a current: the arrow points to the right, its tip is at (0,0) -->
<path id="current" class="ts-dot" d="M0,0 L-10,-4 V4 Z"/>
```

### gate

```svg
<!-- Logic gate (IEC 60617-12): inputs at (0,20) and (0,60), output at (40,40).
     Write its function inside, at (20,28): &amp; is AND, &#8805;1 is OR, =1 is XOR, 1 is a buffer. -->
<rect id="gate" class="ts-part" width="40" height="80"/>
```

### bubble

```svg
<!-- Negation: place it on the pin that is inverted, after the wires.
     For an input, mirror it: transform="translate(x y) scale(-1 1)". -->
<circle id="bubble" class="ts-part" cx="5" r="5"/>
```

### dff

```svg
<!-- D flip-flop: D at (0,20), clock at (0,60), Q at (60,20), inverted Q at (60,60) -->
<g id="dff">
  <rect class="ts-part" width="60" height="80"/>
  <path class="ts-thin" d="M0,53 L10,60 L0,67"/>
  <text class="ts-small" x="7" y="24">D</text>
  <text class="ts-small ts-end" x="53" y="24">Q</text>
  <text class="ts-small ts-end" x="53" y="64"><tspan text-decoration="overline">Q</tspan></text>
</g>
```

### dffr

```svg
<!-- D flip-flop with a reset: D at (0,20), clock at (0,60), Q at (60,20), reset at (20,80) -->
<g id="dffr">
  <rect class="ts-part" width="60" height="80"/>
  <path class="ts-thin" d="M0,53 L10,60 L0,67"/>
  <text class="ts-small" x="7" y="24">D</text>
  <text class="ts-small ts-end" x="53" y="24">Q</text>
  <text class="ts-small ts-mid" x="20" y="74">R</text>
</g>
```

### dffre

```svg
<!-- D flip-flop with an enable and a reset: D at (0,20), enable at (0,40), clock at (0,60), Q at (60,20),
     reset at (20,80). It takes D on a clock edge only while the enable is 1. -->
<g id="dffre">
  <rect class="ts-part" width="60" height="80"/>
  <path class="ts-thin" d="M0,53 L10,60 L0,67"/>
  <text class="ts-small" x="7" y="24">D</text>
  <text class="ts-small" x="7" y="44">EN</text>
  <text class="ts-small ts-end" x="53" y="24">Q</text>
  <text class="ts-small ts-mid" x="20" y="74">R</text>
</g>
```

### latch

```svg
<!-- D latch: D at (0,20), enable at (0,60), Q at (60,20).
     It has no clock triangle: Q follows D while the enable is 1, and keeps its value while it is 0. -->
<g id="latch">
  <rect class="ts-part" width="60" height="80"/>
  <text class="ts-small" x="7" y="24">D</text>
  <text class="ts-small" x="7" y="64">EN</text>
  <text class="ts-small ts-end" x="53" y="24">Q</text>
</g>
```

### mux

```svg
<!-- Multiplexer with two inputs: input 0 at (0,20), input 1 at (0,60), output at (40,40), select at (20,80).
     The output is input 1 while the select is 1, and input 0 while it is 0. -->
<g id="mux">
  <path class="ts-part" d="M0,0 L40,20 V60 L0,80 Z"/>
  <path class="ts-wire" d="M20,70 V80"/>
  <text class="ts-small" x="6" y="24">0</text>
  <text class="ts-small" x="6" y="64">1</text>
</g>
```

### value

```svg
<!-- One value of a bus, one clock period wide (60). Place it with x and y:
     x is the time where the value starts, y is the high level of the row. -->
<path id="value" class="ts-part" d="M0,10 L4,0 H56 L60,10 L56,20 H4 Z"/>
```

### ts-arrow

```svg
<!-- Arrow head of a dimension line or of an axis -->
<marker id="ts-arrow" viewBox="0 0 10 7" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto-start-reverse" markerUnits="userSpaceOnUse">
  <path class="ts-dot" d="M0,0 L10,3.5 L0,7 L2,3.5 Z"/>
</marker>
```

### ts-hatch

```svg
<!-- Hatching: a value that does not matter -->
<pattern id="ts-hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
  <path class="ts-thin" d="M0,0 V6"/>
</pattern>
```

## A symbol that is missing

If a part has no symbol here, draw it as a rectangle of class `ts-part` with its name inside, and its pins on the grid.
Say in your answer that the symbol is a plain box. Do not invent the shape of a standard symbol.
