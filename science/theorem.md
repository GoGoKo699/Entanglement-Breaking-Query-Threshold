# Entanglement-breaking query threshold

For every $`n\geq 2`$, there are two bistochastic channels on dimension $`d=3n`$ with identical Choi spectra and identical Choi marginals. One is entanglement-breaking. The other's Choi state has a negative partial transpose. The two channels have the same statistics averaged over independent input and output frames for every tester with at most $`4n-1`$ calls, including adaptive testers. An invariant measurement on $`4n`$ Choi copies gives strictly positive distinguishing advantage at every choice of frames.

The channel is memoryless. The unknown input and output frames stay fixed across all calls to it, and the tester gets neither a flag label nor an environment output. Choi copies are normalized states throughout. The [bias bounds](bias.md) treat finite confidence separately.

## Choi blocks and separability

Set $`s=15/93`$, $`q=8/93`$, and $`r=10/93`$. In the product basis of two qutrits, let $`\tau(a)`$ have diagonal $`s`$ on the three basis vectors $`|ii\rangle`$ and $`q`$ on the other six. Its only off-diagonal entries and their adjoints are

```math
c_1=r\sqrt a\quad\text{on }|00\rangle\langle11|,
\qquad
c_2=r\sqrt{1-a}\quad\text{on }|00\rangle\langle22|.
```

For $`a\in[0,1]`$, the diagonal on $`\operatorname{span}\{|00\rangle,|11\rangle,|22\rangle\}`$ is scalar, and the off-diagonal part is a star of radius $`\sqrt{c_1^2+c_2^2}=r`$. Thus the spectrum is $`s-r,s,s+r`$ and six copies of $`q`$. The trace is one and the marginals are $`I_3/3`$. Partial transposition on the second site moves an edge between $`|00\rangle`$ and $`|ii\rangle`$ to an edge between $`|0i\rangle`$ and $`|i0\rangle`$. The partial-transpose spectrum is

```math
s,s,s,\ q,q,\ q\pm c_1,\ q\pm c_2.
```

If $`c_1,c_2\leq q`$, the block is separable by an explicit decomposition. For each $`i=1,2`$, average the unnormalized product projector of $`(|0\rangle+|i\rangle)\otimes(|0\rangle+|i\rangle)`$ over $`D\otimes\overline D`$ for diagonal phase matrices $`D`$. Weight this average by $`c_i`$. It supplies the edge coherence and contributes $`c_i`$ to each of the four diagonal entries on those two levels. After subtracting both averages the residual is nonnegative and diagonal. At $`|00\rangle`$ this follows from $`c_1+c_2\leq\sqrt{2}r\lt s`$, and at $`|0i\rangle`$ and $`|i0\rangle`$ it follows from $`c_i\leq q`$. If either edge has $`c_i\gt q`$, the partial transpose has a negative eigenvalue.

Use matched local flags and identify each local system with $`\mathbb C^n\otimes\mathbb C^3`$. For a list $`\mathbf a=(a_1,\ldots,a_n)`$ put

```math
\rho(\mathbf a)=\frac1n\sum_{j=1}^n |jj\rangle\langle jj|_{\rm flags}\otimes\tau(a_j).
```

Its marginals are $`I_d/d`$, so it is the normalized Choi state of a trace-preserving unital channel. All such states have the same spectrum. The channel is entanglement-breaking when every block is separable. If any block has a negative partial transpose, the Choi state does too.

## Matching the two lists

Write $`a=1/2+\sqrt t`$. A block is separable exactly when $`t\leq t_*=49/2500`$, since only the $`c_1`$ edge can exceed $`q`$ on this branch. Let $`b=t_*/4`$ and $`R=\cos(\pi/(2n))`$. Let $`x_j(u)`$ be the roots of the Chebyshev equation $`T_n(x)=u`$ for $`u=0,1/2`$, and set

```math
t_j(u)=t_*-b+\frac bR x_j(u).
```

The nodes lie in $`(0,1/4)`$. The largest root for $`u=0`$ is $`R`$, giving maximum node $`t_*`$. For $`u=1/2`$ the largest root is $`\cos(\pi/(3n))\gt R`$ and the second largest is $`\cos(5\pi/(3n))\lt R`$. Thus exactly one block on the second side has a negative partial transpose.

In the variable $`t`$, the two monic polynomials of degree $`n`$ differ only in their constant coefficient. Newton identities give equal power sums through degree $`n-1`$, and give the first difference

```math
\sum_j t_j(1/2)^n-\sum_j t_j(0)^n
=n\left(\frac{b}{2R}\right)^n.
```

## All testers below the threshold

On $`k`$ Choi copies, average the state under $`U^{\otimes k}\otimes V^{\otimes k}`$ with independent Haar unitaries $`U,V`$. This uses one draw per side for the entire experiment. By Schur–Weyl duality the averaged state lies in the span of permutation pairs $`P_\sigma^A\otimes P_\pi^B`$. Equality of their trace contractions implies equality of the averages. Only the spanning property is needed when $`k\gt d`$.

For any permutation pair, expand the flags in the contraction. The $`A`$ permutation enforces equality of flags along $`\sigma`$, and the $`B`$ permutation does so along $`\pi`$. Thus the flag is constant on each joint orbit of $`\sigma,\pi`$, and each orbit sums independently over flags. The factor from an orbit $`O`$ of size $`m`$ is

```math
n^{-m}\sum_j
\operatorname{Tr}\!\left[
\tau(a_j)^{\otimes m}
\big(P_{\sigma|O}^A\otimes P_{\pi|O}^B\big)
\right].
```

The single-block trace in this sum is polynomial of degree at most $`m`$ in $`c_1,c_2`$. Conjugation by the sign flip on local level 1 or level 2 leaves the trace unchanged and flips just the corresponding coherence. Swapping levels 1 and 2 on both sides exchanges the two coherences and leaves the trace unchanged. The trace is therefore a symmetric polynomial in $`c_1^2,c_2^2`$ of degree at most $`\lfloor m/2\rfloor`$. Substituting $`c_1^2=r^2 a`$ and $`c_2^2=r^2(1-a)`$ gives a polynomial invariant under $`a\mapsto1-a`$, of degree at most $`\lfloor m/4\rfloor`$ in $`t`$.

For $`k\lt 4n`$, each orbit depends only on the matched power sums. All contractions then agree. The identification of these contractions with local-unitary invariant polynomials also underlies the trace-invariant criteria of [Mallick, Gulati and Nechita](https://arxiv.org/abs/2609.29471).

For channels, local Choi conjugation by $`U\otimes V`$ corresponds to conjugating the channel input by $`U^T`$ and the output by $`V`$. The probability of each outcome of a $`k`$-use adaptive tester is multilinear in its $`k`$ channel slots, hence a linear functional of $`J^{\otimes k}`$ when the same channel fills all slots. Here $`J=d\rho`$ is the unnormalized Choi operator. The twirled equality therefore holds for arbitrary adaptive testers as well as measurements of Choi copies. Equal-prior success averaged over the frames is $`1/2`$ for every tester. Guaranteed success over hypotheses and frames cannot exceed this average. Fair guessing attains it.

## The first separating measurement

Let $`\Gamma`$ denote partial transposition on the second site. For $`m=4j`$, the eigenvalues above give

```math
\operatorname{Tr}[(\tau(a)^\Gamma)^m]
=3s^m+6q^m+
2\sum_{h=1}^{2j}\binom{m}{2h}q^{m-2h}r^{2h}
\big[a^h+(1-a)^h\big].
```

This is a polynomial in $`t`$ of degree $`j`$ with leading coefficient $`4r^{4j}`$. At $`m=4n`$, the difference between the two Choi expectations is

```math
\Delta_m
=\operatorname{Tr}[(\rho_{1/2}^\Gamma)^m]
 -\operatorname{Tr}[(\rho_0^\Gamma)^m]
=4n^{1-4n}r^{4n}\left(\frac b{2R}\right)^n\gt 0.
```

Prepare Choi copies with maximally entangled input and reference pairs. Let $`W=P_\gamma^A\otimes P_{\gamma^{-1}}^B`$ for an $`m`$-cycle $`\gamma`$. Its Hermitian part $`A=(W+W^\dagger)/2`$ has norm at most one and expectation $`\operatorname{Tr}[(\rho^\Gamma)^m]`$. Let $`a_{\rm mid}`$ be the midpoint of the two expectations. The effect $`I/2+(A-a_{\rm mid}I)/4`$ lies between zero and identity because $`\|A\|_\infty\leq 1`$ and $`|a_{\rm mid}|\leq 1`$. Assign this effect to the NPT hypothesis. The success probability on either hypothesis is $`1/2+\Delta_m/8`$, uniformly in the unknown frames. Across the full flagged family, the moments of orders $`4,8,\ldots,4n`$ are triangular in the power sums of $`t`$. Exact values determine their multiset and decide whether the largest node exceeds $`t_*`$.

## Exact distance to entanglement-breaking channels

Let $`\delta=c_1-q\gt 0`$ in the unique offending flag. Clipping that coherence to $`q`$ gives an entanglement-breaking channel by the product decomposition and leaves both Choi marginals unchanged. The unnormalized Choi difference on the offending flag is

```math
3\delta\big(|00\rangle\langle11|+|11\rangle\langle00|\big).
```

For a purified input $`\sum_i |u_i\rangle_R|i\rangle_A`$, with indices 0 and 1 in that flag, the output difference has trace norm $`6\delta\|u_0\|\|u_1\|\leq3\delta`$. This gives the diamond-norm upper bound.

For the reverse bound, send half of the maximally entangled pair on those two levels. The partial transpose of the output has expectation $`-3\delta/2`$ on the antisymmetric unit vector $`|\psi_-\rangle=(|01\rangle-|10\rangle)/\sqrt2`$. The partial transpose $`(|\psi_-\rangle\langle\psi_-|)^\Gamma`$ has operator norm $`1/2`$ and is nonnegative in expectation on any separable output. Every entanglement-breaking channel must therefore differ on this input by at least $`3\delta`$ in trace norm. The exact half-diamond distance to the set of entanglement-breaking channels is $`3\delta/2`$.

The excess of the top node over $`t_*`$ is $`b[\cos(\pi/(3n))/R-1]=\Theta(n^{-2})`$. The map from that node to $`c_1`$ has positive finite derivative near $`t_*`$. Hence the half-diamond distance is $`\Theta(n^{-2})`$.
