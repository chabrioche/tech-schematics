# Right triangles, vectors, intervals and conditional probability

*Mathematics · Revision sheet 4 · A fictional course*

> **Summary.** Four results to know, each with its statement, one figure and one worked example: the theorem
> of Pythagoras, the sum and the norm of vectors, the solution set of a double inequality, and the product rule
> on a probability tree.

## 1. The right triangle

**Theorem (Pythagoras).** In a triangle with a right angle, the hypotenuse $c$ and the two other sides $a$ and
$b$ satisfy

$$c^{2} = a^{2} + b^{2} \tag{1}$$

**Definition.** For the angle $\alpha$ between $b$ and $c$, $\tan \alpha = a / b$.

![A right triangle with sides 3, 4 and 5](right-triangle.svg)

**Figure 1.** A triangle with a right angle at $C$. The hypotenuse $c$ is the side in front of the right angle.

**Example.** With $a$ = 3 and $b$ = 4, equation (1) gives $c^{2}$ = 9 + 16 = 25, so $c$ = 5. Then
$\tan \alpha$ = 0.75, so $\alpha = \arctan 0.75 \approx 36.9°$.

## 2. Vectors in the plane

**Definition.** For $\vec{u} = (u_x, u_y)$ and $\vec{v} = (v_x, v_y)$,

$$\vec{u} + \vec{v} = (u_x + v_x,\ u_y + v_y), \qquad \lVert \vec{u} \rVert = \sqrt{u_x^{2} + u_y^{2}} \tag{2}$$

The norm is the theorem of Pythagoras in the triangle with the sides $u_x$ and $u_y$.

![The vectors u and v, and their sum, on a grid](vector-sum.svg)

**Figure 2.** The vectors $\vec{u}$ = (3, 1) and $\vec{v}$ = (2, 3), and their sum. The dotted lines close the
parallelogram.

**Example.** $\vec{u} + \vec{v}$ = (3 + 2, 1 + 3) = (5, 4), and $\lVert \vec{u} + \vec{v} \rVert = \sqrt{41} \approx 6.40$.
The triangle inequality holds: $\sqrt{41} \le \sqrt{10} + \sqrt{13} \approx 6.77$.

## 3. Intervals

**Rule.** An inequality keeps its direction when the same number is added to each part, or when each part is
divided by a positive number.

**Example.** Solve $-5 \le 2x - 1 < 5$. Add 1 to each part, then divide by 2:

$$-5 \le 2x - 1 < 5 \iff -4 \le 2x < 6 \iff -2 \le x < 3 \tag{3}$$

The solution set is the interval $[-2,\ 3)$.

![The interval from minus 2 to 3 on a number line](interval.svg)

**Figure 3.** The solutions of equation (3) on a number line: −2 is a solution, and 3 is not.

## 4. Conditional probability

**Product rule.** For two events $A$ and $B$,

$$P(A \cap B) = P(A)\,P(B \mid A) \tag{4}$$

On a tree, the probability of a path is the product of the probabilities along it, and the probability of an
event is the sum over its paths.

**Example.** A bag holds 3 red marbles and 2 blue marbles. Two marbles are taken, and the first one is not put
back. After a red marble, 2 red and 2 blue marbles are left, so $P(\text{blue} \mid \text{red})$ = 2/4.

![A tree with two levels and four results](probability-tree.svg)

**Figure 4.** The tree of the two marbles. The two gray results are the paths with one marble of each colour.

**Table 1.** Probability of each event, from figure 4.

| Event | Paths | Probability |
| --- | --- | --- |
| One marble of each colour | red, blue and blue, red | 3/10 + 3/10 = 3/5 |
| Two marbles of the same colour | red, red and blue, blue | 3/10 + 1/10 = 2/5 |
| The second marble is blue | red, blue and blue, blue | 3/10 + 1/10 = 2/5 |
| Any result | All four | 1 |

## 5. Exercises

1. A right triangle has the sides $a$ = 5 and $b$ = 12. Find $c$. *Answer: 13.*
2. Find $\vec{u} - \vec{v}$ and its norm for the vectors of figure 2. *Answer: (1, −2) and $\sqrt{5}$.*
3. Solve $3x + 2 > -4$. *Answer: $x > -2$, the interval $(-2,\ +\infty)$.*
4. With the bag of part 4, find the probability that the first marble was red if the second one is blue.
   *Answer: (3/10) / (2/5) = 3/4.*
