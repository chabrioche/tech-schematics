# Static equilibrium, harmonic motion and thin lenses

*Physics · Worksheet 3 with answers · A fictional course*

> **Summary.** Three solved exercises, each from one law: the first law of Newton for a crate at rest on a
> slope, the second law for a mass on a spring, and the conjugate relation of a thin lens. Take
> $g$ = 9.81 m/s². The answers have two or three significant figures, as the data do.

## 1. A crate at rest on a slope

A crate of mass $m$ = 20 kg is at rest on a slope at $\theta$ = 30° (figure 1). Three forces act on it: its
weight $\vec{P}$, the reaction $\vec{N}$ of the slope and the friction $\vec{f}$.

![A crate on a slope with its weight, the reaction of the slope and the friction](forces-on-a-slope.svg)

**Figure 1.** The three forces on the crate. The length of each arrow shows the size of the force.

The crate is at rest, so the first law of Newton gives

$$\vec{P} + \vec{N} + \vec{f} = \vec{0} \tag{1}$$

On an axis along the slope and an axis at a right angle to it, equation (1) is

$$f = P \sin\theta, \qquad N = P \cos\theta \tag{2}$$

1. **The weight.** $P = mg$ = 20 × 9.81 = 196 N.
2. **The reaction.** $N$ = 196 × cos 30° = 170 N.
3. **The friction.** $f$ = 196 × sin 30° = 98.1 N.
4. **The friction coefficient.** The crate stays at rest while $f \le \mu N$. With equation (2),
   $\mu \ge \tan\theta$ = 0.58. The mass does not matter.

## 2. A mass on a spring

A mass $m$ = 0.50 kg moves without friction on a spring of stiffness $k$. At $t$ = 0 it is let go, with no
speed, at $x$ = 5.0 cm from its rest position.

The second law of Newton, with the force $-kx$ of the spring, gives the equation of the motion:

$$m\,\ddot{x} = -kx \tag{3}$$

Its solution for these initial conditions is

$$x(t) = A \cos(\omega t), \qquad \omega = \sqrt{\frac{k}{m}} = \frac{2\pi}{T} \tag{4}$$

![Two periods of the position of the mass against the time](oscillation.svg)

**Figure 2.** The position $x$ of the mass against the time $t$, from equation (4).

1. **Amplitude and period.** On figure 2, $A$ = 5.0 cm and $T$ = 2.0 s, so $\omega = \pi$ rad/s = 3.1 rad/s.
2. **The stiffness.** From equation (4), $k = m\omega^{2} = 4\pi^{2} m / T^{2}$ = 4.9 N/m.
3. **The highest speed.** $\dot{x} = -A\omega \sin(\omega t)$, so $v_\text{max} = A\omega$ = 0.16 m/s, when the
   mass goes through $x$ = 0.
4. **The energy.** $E = \tfrac{1}{2} k A^{2}$ = 6.2 mJ. It is the same at any time: at $x$ = 0 it is
   $\tfrac{1}{2} m v_\text{max}^{2}$.

## 3. A thin converging lens

An object of height $h$ = 2.0 cm is at a distance $d$ = 15 cm from a thin converging lens of focal length
$f$ = 10 cm. Its image is at a distance $d'$ on the other side. The conjugate relation and the magnification
are

$$\frac{1}{d} + \frac{1}{d'} = \frac{1}{f}, \qquad \gamma = -\frac{d'}{d} \tag{5}$$

![Three rays from the top of the object through a converging lens meet at the image](converging-lens.svg)

**Figure 3.** The image of the object. Ray 1 is parallel to the axis, then goes through $F'$. Ray 2 goes
through the centre $O$ and stays straight. Ray 3 goes through $F$, then is parallel to the axis.

1. **The place of the image.** $1/d'$ = 1/10 − 1/15 = 1/30, so $d'$ = 30 cm: 3 $f$ from the lens, as on
   figure 3.
2. **Its size.** $\gamma$ = −30/15 = −2.0: the image is 4.0 cm high and upside down.
3. **Its nature.** $d' > 0$: the rays really meet, so the image is real. A screen at 30 cm shows it.
