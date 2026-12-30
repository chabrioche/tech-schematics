# The first-order RC high-pass filter

*Electronics · Lesson 7 · A fictional course*

> **Summary.** A capacitor in series and a resistor to ground make a voltage divider that depends on the
> frequency. We derive its transfer function, its gain and its phase, and read them on a Bode plot. At the
> cut-off frequency $f_\text{c} = 1/(2\pi RC)$ the gain is −3 dB and the output is 45° ahead of the input. The
> transfer function has one zero at the origin and one pole at $-1/(RC)$.

## 1. The circuit

![A source, a capacitor in series and a resistor to ground](high-pass-circuit.svg)

**Figure 1.** An RC high-pass filter. The capacitor $C$ is in series with the signal, and the output
$v_\text{out}$ is across the resistor $R$. Here $R$ = 10 kΩ and $C$ = 100 nF.

For a sine input of frequency $f$, with $\omega = 2\pi f$, the impedance of the capacitor is
$Z_C = 1/(\mathrm{j}\omega C)$. The two parts carry the same current, so they make a voltage divider:

$$H(\mathrm{j}\omega) = \frac{V_\text{out}}{V_\text{in}} = \frac{R}{R + Z_C} = \frac{\mathrm{j}\omega RC}{1 + \mathrm{j}\omega RC} \tag{1}$$

The cut-off frequency is the one where $\omega RC = 1$:

$$f_\text{c} = \frac{1}{2\pi RC} = \frac{1}{2\pi \times 10^{4} \times 10^{-7}} \approx 159\ \text{Hz} \tag{2}$$

With $x = f / f_\text{c}$, equation (1) is $H = \mathrm{j}x / (1 + \mathrm{j}x)$.

## 2. Gain and phase

The modulus and the argument of $H$ are

$$\lvert H \rvert = \frac{x}{\sqrt{1 + x^{2}}}, \qquad \arg H = 90° - \arctan x \tag{3}$$

and the gain in decibels is $G = 20 \log_{10} \lvert H \rvert$.

![The gain and the phase of the filter from 1 Hz to 10 kHz](high-pass-bode.svg)

**Figure 2.** The Bode plot of the filter, from equation (3). The dashed lines are the asymptotes, and the
dotted line is the cut-off frequency.

**Table 1.** Three regions of the Bode plot.

| Region | $\lvert H \rvert$ | $G$ | $\arg H$ |
| --- | --- | --- | --- |
| $f \ll f_\text{c}$ | $\approx x$ | $20 \log_{10} x$: +20 dB per decade | $\to 90°$ |
| $f = f_\text{c}$ | $1/\sqrt{2}$ | −3 dB | 45° |
| $f \gg f_\text{c}$ | $\to 1$ | $\to$ 0 dB | $\to 0°$ |

## 3. Phasors at the cut-off frequency

At $f = f_\text{c}$ the two impedances have the same modulus, $\lvert Z_C \rvert = R$, so the two voltages have
the same length. The voltage of a capacitor is 90° behind its current, and the voltage of a resistor is in
phase with it: $V_R$ and $V_C$ are at a right angle (figure 3). Their sum is the input, so

$$\lvert V_R \rvert = \lvert V_C \rvert = \frac{\lvert V_\text{in} \rvert}{\sqrt{2}} \tag{4}$$

![Three phasors: the input on the real axis, the output 45 degrees ahead, the capacitor 45 degrees behind](high-pass-phasors.svg)

**Figure 3.** The phasors at $f = f_\text{c}$. The input $V_\text{in}$ is the reference. The dotted lines show
that $V_R + V_C = V_\text{in}$.

## 4. Pole and zero

With $s = \mathrm{j}\omega$ and $\omega_\text{c} = 1/(RC)$ = 1000 rad/s, equation (1) is

$$H(s) = \frac{s}{s + \omega_\text{c}} \tag{5}$$

It has one zero at $s = 0$ and one pole at $s = -\omega_\text{c}$.

![One zero at the origin and one pole at minus 1000 radians per second](high-pass-poles.svg)

**Figure 4.** The pole and the zero of the filter, in radians per second. The zero at the origin removes the
constant part of the signal. The pole is in the left half of the plane: the filter is stable.

## 5. Exercises

1. Find the gain at 15.9 Hz. *Answer: $x$ = 0.1, so $G \approx$ −20 dB.*
2. Which part do you change to move $f_\text{c}$ to 1.59 kHz? *Answer: $R$ to 1 kΩ, or $C$ to 10 nF.*
3. Where does the pole go if $R$ is two times larger? *Answer: to −500 rad/s.*
