# A cycle family with an exact distance to entanglement breaking

The main qutrit-block construction achieves an exact threshold of $`4n`$ calls in local dimension $`3n`$. The cycle construction gives a threshold of $`d`$ calls in every dimension $`d\ge3`$ and an entangled endpoint at half-diamond distance of order $`d^{-2}`$ from entanglement breaking. Its constant-error query bound is tight with unknown basis phases, and with unknown basis permutations as well for $`d\ge4`$.

## Construction and separability

Use indices modulo $`d`$ and put $`\alpha=\pi/d`$ and $`c=2\cos\alpha`$. For $`\phi\in[-\pi,\pi]`$, let $`B_\phi`$ have diagonal $`c`$ and forward cycle entries $`(B_\phi)_{i,i+1}=-e^{i\phi/d}`$, with conjugate reverse entries and zero elsewhere. The eigenvalues are $`c-2\cos((\phi+2\pi j)/d)`$ for $`j=0,\ldots,d-1`$. In particular $`B_{\pm\pi}`$ are positive semidefinite.

Conjugate $`B_\pi`$ by a diagonal unitary to make its path entries $`-1`$ and the seam entry $`+1`$. This real matrix is $`\sum_i v_i v_i^\dagger`$. For each $`i=0,\ldots,d-3`$, vector $`v_i`$ is supported on $`i,i+1,d-1`$, with entries $`\sqrt{p_i},-1/\sqrt{p_i},t_i/\sqrt{p_i}`$, where

```math
p_i=\frac{\sin((i+2)\alpha)}{\sin((i+1)\alpha)},\qquad
t_i=\frac{\sin\alpha}{\sin((i+1)\alpha)}.
```

Indeed $`p_i+1/p_{i-1}=c`$ for the interior pivots and $`t_i=t_{i-1}/p_{i-1}`$, so the non-neighbor entries in the final column cancel. The last diagonal is $`\sum_i t_i^2/p_i=\sin\alpha[\cot\alpha-\cot((d-1)\alpha)]=c`$. Change the phases of the vectors back to those of $`B_\pi`$, and let $`A`$ be the cyclic average of $`\sum_i |v_i||v_i|^{\mathsf T}`$. The gauge phases leave $`A`$ unchanged. Its entries at offsets $`0,\pm1`$ are $`c,1`$, respectively. For offsets $`2\le k\le d-2`$ the entries are $`4\sin\alpha/[d\sin(k\alpha)]`$. Set

```math
Z_d=\sum_{i,j} A_{ij}
    =d(c+2)+4\sin\alpha\sum_{k=2}^{d-2}\frac{1}{\sin(k\alpha)}
    =4d+O(\log d).
```

The empty sum is zero. The asymptotic estimate follows from $`\sin(k\pi/d)\ge 2\min(k,d-k)/d`$. Define the normalized Choi state with the input register first by

```math
\rho_\phi=Z_d^{-1}\left[\sum_{i,j}A_{ij}|ij\rangle\langle ij|
       +\sum_{i\ne j}(B_\phi)_{ij}|ij\rangle\langle ji|\right].
```

The only off-diagonal blocks of $`\rho_\phi`$ are two-by-two blocks with unnormalized diagonal $`(1,1)`$ and an off-diagonal entry of modulus $`1`$. Thus all $`\rho_\phi`$ are positive and share the same spectrum. Both marginals are $`I/d`$ by circulant symmetry, so the states represent unital trace-preserving channels $`\mathcal N_\phi`$. On the diagonal operator space each channel acts by $`dA/Z_d`$. Each neighboring pair of off-diagonal matrix units is interchanged with phase weights of modulus $`d/Z_d`$. The channel vanishes on the remaining off-diagonal units. The Liouville singular values therefore agree. Both spectral equalities persist under independent input and output unitary changes of basis.

For a Gram vector $`v`$ of $`B_\pi`$, take local vectors $`x_i=\sqrt{|v_i|}e^{i\arg(v_i)}`$ and $`y_i=\sqrt{|v_i|}`$, with zero entries where $`v_i=0`$. Starting with the unnormalized product projector of $`x\otimes y`$, a common diagonal-unitary average leaves the product-basis diagonal $`|v_i||v_j|`$ and the flip coefficients $`v_i\overline{v_j}`$. Sum over the Gram vectors and then average over simultaneous cyclic shifts. The result is $`Z_d\rho_\pi`$, because $`B_\pi`$ is already circulant. This proves separability. Complex conjugation gives separability of $`\rho_{-\pi}`$. The decomposition uses the local cyclic-phase-invariant state representation. [Gulati, Nechita and Singh](https://arxiv.org/html/2501.04786v2), Sections III.3 and IV. [Nechita and Singh](https://arxiv.org/abs/2007.11219), Section 6.

## Exact half-diamond distance

Write $`r=1/Z_d`$ and $`p=dr`$. The partial transpose of $`\rho_\phi`$ has block $`rB_\phi`$ on the span of the $`|ii\rangle`$ and the original diagonal on its complement. The vector $`|\Omega\rangle=d^{-1/2}\sum_i|ii\rangle`$ has eigenvalue $`2r[\cos\alpha-\cos(\phi/d)]`$. The witness $`W=(|\Omega\rangle\langle\Omega|)^\Gamma`$ has norm $`1/d`$ and nonnegative expectation on all separable states. It lower bounds the half trace distance to separability by $`p[\cos(\phi/d)-\cos\alpha]`$. Sending half of a maximally entangled state through the channel gives the same lower bound in half diamond norm to every entanglement-breaking channel. [Horodecki, Shor and Ruskai](https://arxiv.org/abs/quant-ph/0302031).

Take the convex combination of $`\rho_\pi`$ and $`\rho_{-\pi}`$ that keeps the imaginary part of each forward edge of $`\rho_\phi`$. The real part changes by magnitude $`r[\cos(\phi/d)-\cos\alpha]`$ and all other entries agree. For the channel difference $`\Delta`$ with unnormalized Choi matrix $`J_\Delta`$, the dual bound is $`\|\Delta\|_\diamond\le\|\operatorname{Tr}_{\rm out}|J_\Delta|\|_\infty`$. The upper bound equals $`2p[\cos(\phi/d)-\cos\alpha]`$, since each input label meets two changed edges. Therefore

```math
\inf_{\mathcal M\ \mathrm{entanglement\ breaking}}
  \frac12\|\mathcal N_\phi-\mathcal M\|_\diamond
  =p\big[\cos(\phi/d)-\cos(\pi/d)\big].
```

At $`\phi=0`$ the distance is asymptotic to $`\pi^2/(8d^2)`$. [Watrous](https://arxiv.org/abs/0901.4709).

## Exact query threshold with arbitrary unknown bases

The promise is a fixed channel in the input/output unitary orbit of $`\mathcal N_\pi`$ or $`\mathcal N_\phi`$ for known $`|\phi|\lt \pi`$. The rotations stay fixed across calls. In a diagonal-phase average of the Choi tensor power, a monomial containing flip coefficients survives only when the signed counts of all cycle edges coincide, by conservation at each vertex. A nonzero common count requires at least $`d`$ factors. When $`k\lt d`$, every surviving monomial in the $`k`$-fold tensor has zero signed count on each edge and is independent of $`\phi`$. Averaging subsequently over the independent full unitary groups gives identical $`k`$-fold tensors for the arbitrary-frame promise. Each $`k`$-call adaptive tester outcome is linear in that tensor. The two equal orbit priors therefore force zero minimax advantage. [Chiribella, D’Ariano and Perinotti](https://arxiv.org/abs/0904.4483).

At order $`d`$, prepare one normalized Choi state per call and measure the Hermitian part of opposite $`d`$-cycle permutations on the input-reference and output registers. The expectation is the invariant $`\operatorname{Tr}[(\rho_\phi^\Gamma)^d]`$. The only length-$`d`$ closed walks in $`B_\phi`$ that depend on $`\phi`$ wind once around the cycle, clockwise or counterclockwise. The moment difference from $`\phi=\pi`$ is $`2d(-r)^d[\cos\phi+1]`$, which is nonzero. Centering the observable by the midpoint of the two means and rescaling it to a binary effect gives positive minimax advantage. At $`\phi=0`$ the absolute moment gap is $`4dr^d`$. [Yu, Imai and Gühne](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.127.060504).

## Constant-error discrimination with unknown phases

Fix $`0\le\phi\lt \pi`$ and compare it to $`\pi`$. An adaptive tester needs $`\Omega(d^2/(\pi-\phi)^2)`$ calls for constant advantage even with supplied bases. The bound $`Z_d\le3dc`$ follows from the three-coordinate supports of the Gram vectors and gives $`p\ge1/6`$. Use a Stinespring isometry $`V_\theta`$ built from the neighboring Kraus operators

```math
K_i(\theta)=\sqrt p\left(e^{i\theta/2}|i+1\rangle\langle i|
                   -e^{-i\theta/2}|i\rangle\langle i+1|\right),\qquad
\theta=\phi/d,
```

and the fixed computational-basis measure-and-prepare Kraus operators for the remaining diagonal Choi entries. The overlap is

```math
V_\theta^\dagger V_{\theta'}
    =gI,\qquad g=1-2p+2p\cos((\theta'-\theta)/2).
```

Purify the tester and retain each environment register. Cancelling common isometries from the last query backwards gives inner product $`g^k`$ of the final purifications. The success probability for equally likely canonical channels is at most $`\tfrac12+\tfrac12\sqrt{1-g^{2k}}`$. For $`\theta'-\theta=(\pi-\phi)/d`$ this gives the lower bound, which also applies to unknown-frame promises containing the canonical representatives.

When the basis phases are unknown, a matching upper bound uses single-call probes. On each edge, input the equal superposition of its two basis states. Measure the two quadratures of the corresponding output coherence in separate shots. Dividing the means by $`p`$ gives an unbiased complex estimate $`\widehat z_i`$ of the unit-modulus edge factor after removing the known minus sign. With $`m`$ shots per quadrature, $`\mathbb E|\widehat z_i-z_i|^2\le 2/(mp^2)`$. The independent product estimates the invariant $`\prod_i z_i=e^{i\phi}`$ and has variance at most $`(1+2/(mp^2))^d-1`$. Taking $`m=O(d/(\pi-\phi)^2)`$ with a suitable constant resolves the two fluxes at constant error. Every probe is charged.

For unknown basis permutations and $`d\ge4`$, the input and output labels can first be paired using computational-basis transition probabilities. The matching output has weight $`pc`$, the two neighbors have weight $`p`$, and all other weights are uniformly smaller. Empirical estimates from $`O(\log d)`$ trials per input recover the cyclic adjacency with constant success, for $`O(d\log d)`$ extra calls. Reversing the chosen orientation conjugates the flux estimate and preserves its distance from $`-1`$.

The optimal constant-error query count with arbitrary unknown unitary frames remains open for this family. The moment test gives positive advantage at $`d`$ calls. All Liouville singular moments coincide on the pair, including the first moment used for entanglement-preservation witnesses. [Niwa, Rossi, Taranto and Murao](https://arxiv.org/html/2506.24112v2), section on learning singular-value moments. [Shaglel and Imai](https://arxiv.org/abs/2606.03722), section on entanglement-breaking and entanglement-preserving channels.
