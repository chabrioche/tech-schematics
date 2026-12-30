# The RC high-pass filter

*Electronics · Lesson 7 · A fictional course*

A high-pass filter keeps the fast changes of a signal and removes the slow ones. The simplest one has two parts:
a capacitor and a resistor.

## The circuit

![A source, a capacitor in series and a resistor to ground](high-pass-circuit.svg)

**Figure 1.** An RC high-pass filter. The capacitor *C* is in series with the signal, and the output
*v*<sub>out</sub> is across the resistor *R*.

The capacitor and the resistor make a voltage divider. The impedance of the capacitor is 1 / (j2π*fC*): it is
large at a low frequency and small at a high one. So a slow signal stays on the capacitor, and a fast signal
goes to the output.

The transfer function is:

*H*(*f*) = *v*<sub>out</sub> / *v*<sub>in</sub> = (j*f* / *f*<sub>c</sub>) / (1 + j*f* / *f*<sub>c</sub>)

where *f*<sub>c</sub> = 1 / (2π*RC*) is the cut-off frequency. With *R* = 10 kΩ and *C* = 100 nF,
*f*<sub>c</sub> ≈ 159 Hz.

## The frequency response

![The gain and the phase of the filter from 1 Hz to 10 kHz](high-pass-bode.svg)

**Figure 2.** The Bode plot of the filter. The top frame is the gain |*H*| = (*f* / *f*<sub>c</sub>) /
√(1 + (*f* / *f*<sub>c</sub>)²), in decibels. The bottom frame is the phase arg *H* = 90° − arctan(*f* /
*f*<sub>c</sub>). The dotted line is the cut-off frequency.

Read three things on it:

1. **Under *f*<sub>c</sub>,** the gain rises by 20 dB for each decade: a frequency ten times lower gives an
   output ten times smaller.
2. **At *f*<sub>c</sub>,** the gain is −3 dB: the output is the input divided by √2. The phase is 45°.
3. **Above *f*<sub>c</sub>,** the gain is 0 dB and the phase goes to 0°: the output is the same as the input.

## At the cut-off frequency

![Three phasors: the input on the real axis, the output 45 degrees ahead, the capacitor 45 degrees behind](high-pass-phasors.svg)

**Figure 3.** The phasors at *f* = *f*<sub>c</sub>. The input *V*<sub>in</sub> is the reference. The voltage of
the resistor *V*<sub>R</sub> is the output, and *V*<sub>C</sub> is the voltage of the capacitor. The dotted
lines show that *V*<sub>R</sub> + *V*<sub>C</sub> = *V*<sub>in</sub>.

At this frequency the two impedances have the same size, so the two voltages have the same length:
*V*<sub>in</sub> / √2. They are at a right angle, because the current is the same in both parts and the voltage
of a capacitor is 90° behind its current.

## Pole and zero

With *s* = j2π*f* and ω<sub>c</sub> = 1 / (*RC*) = 1000 rad/s, the transfer function is
*H*(*s*) = *s* / (*s* + ω<sub>c</sub>).

![One zero at the origin and one pole at minus 1000 radians per second](high-pass-poles.svg)

**Figure 4.** The pole and the zero of the filter, in radians per second. The zero at the origin removes the
constant part of the signal. The pole is in the left half of the plane: the filter is stable.

## Check that you understand

1. What is the gain at 15.9 Hz? *About −20 dB.*
2. Which part do you change to move *f*<sub>c</sub> to 1.59 kHz? *R to 1 kΩ, or C to 10 nF.*
3. Where does the pole go if *R* is two times larger? *To −500 rad/s.*
