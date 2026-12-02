# Distinguishing bias and confidence

The [query threshold](theorem.md) concerns the first number of calls for which guaranteed success can exceed $`1/2`$ uniformly over unknown fixed frames. For the two Chebyshev channels, the advantage at that first order is positive and exponentially bounded. With known aligned frames, obtaining any fixed positive advantage requires order $`n^2`$ calls.

## Bias at the first separating order

Let $`m=4n`$ and let $`\Delta_m`$ be the partial-transpose moment contrast in the theorem. If $`\beta_m`$ denotes the optimal guaranteed advantage for adaptive channel testers, then

```math
\frac{\Delta_m}{8}\leq \beta_m\leq \frac12(3r)^m,
\qquad
\Delta_m=4n^{1-4n}r^{4n}\left(\frac b{2R}\right)^n.
```

The cycle measurement gives the lower bound. To obtain the upper bound, decompose each channel in its unrotated frame as $`\mathcal C_u=\mathcal D+\mathcal H_u`$ for $`u=0,1/2`$. Here $`\mathcal D`$ is the common channel with the diagonal Choi operator. The Hermiticity-preserving map $`\mathcal H_u`$ contains just the two coherences in each flag. This decomposition also holds after rotating each map by the input and output frames.

Consider a term of the multilinear expansion of the tester with a specified subset of slots filled by $`\mathcal H_u`$ and the rest by $`\mathcal D`$. The mixed Choi tensor twirl can be checked with the same permutation contractions as in the theorem. On an orbit with $`h`$ coherence slots, the block sign flips and swap are still symmetries because the diagonal slots are unchanged by those conjugations. The orbit factor is therefore polynomial of degree at most $`\lfloor h/4\rfloor`$ in $`t`$ before summation over flags. If there are fewer than $`4n`$ coherence slots in the term, the power-sum match makes the Haar averages coincide. At $`m=4n`$, only the term with all slots filled by $`\mathcal H_u`$ can contribute a difference.

For any pure input with a reference, write its components in one flag as $`|u_i\rangle_R|i\rangle_A`$ for $`i=0,1,2`$. The output of the coherence map in that flag is a Hermitian star. Its trace norm is

```math
6\|u_0\|\sqrt{c_1^2\|u_1\|^2+c_2^2\|u_2\|^2}
\ \leq\ 3r\big(\|u_0\|^2+\|u_1\|^2+\|u_2\|^2\big).
```

The flag outputs have orthogonal support, giving norm at most $`3r`$ on any normalized input after summing over flags. By convexity and the decomposition of a Hermitian operator into positive and negative parts, the same map with any reference increases Hermitian trace norm by a factor at most $`3r`$. This bound holds in every rotated frame. Interleaving the coherence map with the tester's trace-preserving controls gives a final Hermitian operator of trace norm at most $`(3r)^m`$. Thus the two Haar-averaged all-coherence terms differ in trace norm by at most $`2(3r)^m`$. The equal-prior advantage is at most one quarter of that bound.

For a tester given Choi copies, the analogous argument yields upper bound $`(2r)^m/2`$, since the coherence-only part of each normalized Choi state has trace norm $`2r`$.

## Constant advantage with known frames

For this comparison the frames and the correspondence of flags are known. Pair the roots on the two sides in decreasing order. For $`j=0,\ldots,n-1`$, their angles satisfy

```math
\theta_j(0)=\frac{(j+1/2)\pi}{n},
\qquad
\theta_j(1/2)=\theta_j(0)+(-1)^{j+1}\frac{\pi}{6n}.
```

The formulas follow by solving $`\cos(n\theta)=u`$ once in each consecutive half-period. Since $`R\geq 1/2`$, the $`t`$ nodes stay between $`t_*/4`$ and $`5t_*/4`$, and corresponding nodes differ by at most $`2b\pi/(6n)`$. The values of $`a`$ and $`1-a`$ are at least $`1/4`$. Consequently both square roots in $`c_i`$ have derivative of absolute value at most one with respect to $`a`$, and $`a=1/2+\sqrt t`$ has derivative at most $`1/\sqrt{t_*}`$. The difference between the two blocks has operator norm

```math
\sqrt{(\Delta c_1)^2+(\Delta c_2)^2}
\leq \frac{\sqrt2 r\pi\sqrt{t_*}}{12n}
\leq \frac{s-r}{n}.
```

Let $`\overline{\mathcal C}=(\mathcal C_{1/2}+\mathcal C_0)/2`$ and $`\Delta\mathcal C=\mathcal C_{1/2}-\mathcal C_0`$. The endpoint maps

```math
\mathcal D_\pm=\overline{\mathcal C}\pm\frac n2\Delta\mathcal C
```

are channels. On each matched flag their Choi midpoint is strictly positive on the shared support, with minimum eigenvalue at least $`s-r`$ in normalized block units. The extrapolation changes it in operator norm by at most $`(s-r)/2`$. The maps preserve the trace, since $`\Delta\mathcal C`$ is trace annihilating. The original channels are mixtures of these same endpoints, with probabilities $`1/2\pm1/(2n)`$ on $`\mathcal D_+`$.

Any adaptive protocol for discriminating the channels can therefore be simulated by drawing one fresh coin per call, applying the indicated endpoint, and withholding the coin record. Even giving that record to the tester cannot exceed optimal discrimination of the two coin distributions. Their one-draw relative entropy is

```math
\frac1n\log\frac{n+1}{n-1}\leq \frac4{n^2}.
```

After $`k`$ calls, Pinsker's inequality gives advantage above $`1/2`$ at most $`\sqrt{k/2}/n`$. A fixed positive advantage requires $`\Omega(n^2)`$ calls, even with adaptive queries and known frames.

For a matching upper bound, take a flag with a root angle closest to $`\pi/2`$. The two angles stay in $`[\pi/6,5\pi/6]`$ and differ by $`\pi/(6n)`$. Thus their cosines, their nodes and their first coherences differ by $`\Theta(1/n)`$. In that flag prepare a maximally entangled pair on levels 0 and 1, then measure the Hermitian coherence $`|00\rangle\langle11|+|11\rangle\langle00|`$ on reference and output. It has norm one and expectation $`3c_1`$. Independent repetitions distinguish the known means with constant error below $`1/2`$ in $`O(n^2)`$ calls using a midpoint threshold.

The unknown-frame first separating order and the aligned-frame constant-confidence cost answer different discrimination questions. The bounds above leave the optimal positive bias at the first separating order and the unknown-frame constant-confidence cost open.
