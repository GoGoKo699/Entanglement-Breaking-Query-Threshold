# Learn the query threshold

A noisy memory can still preserve entanglement with a reference even when its Choi spectrum matches that of a measure-and-prepare channel. The question is how many calls a tester needs to see any distinction when the device's input and output bases are unknown and fixed. The [30-milestone map](MILESTONES.md) follows the proof from the physical channel to the first informative collective measurement.

## Textbook bridge

The educational anchor is John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author provides a [chapter-by-chapter manuscript](https://cs.uwaterloo.ca/~watrous/TQI/) with the section numbering used below.

| Read in Watrous | Use it here |
| --- | --- |
| §§2.1.2–2.1.3 on states and reductions, §2.2.2 on channel representations, §2.3.1 on measurements | Read the Choi operator as a bipartite state after normalization. Use its two reductions to check trace preservation and unitality. Translate observable means into binary-effect probabilities. [Operational model](../science/model.md) · [Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) |
| §3.1.1 on state discrimination, §§3.3.1–3.3.3 on channel discrimination and the completely bounded trace norm | Use half the diamond norm as an operational channel distance. Theorem 3.51 gives the pure-input optimization for a Hermiticity-preserving difference map. [Threshold and distance](../science/theorem.md) · [Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) |
| §6.1.1 on separable operators and states, §6.2.3 on partial transposition, Exercise 6.1 on entanglement-breaking channels | Connect a separable Choi operator to measure-and-prepare behavior on every input. Use negative partial transpose as a certificate on the other side of the promise. [Flagged construction](../science/theorem.md) · [Chapter 6](https://cs.uwaterloo.ca/~watrous/TQI/TQI.6.pdf) |
| §§7.1.1–7.1.2 on tensor permutations and §7.2.1 on Haar measure | Use Theorem 7.11 and the finite-dimensional double-commutant theorem to identify the permutation span, and use Haar invariance to project onto it. Apply this independently to the reference and output copies. [Tensor-power calculation](../science/theorem.md) · [Chapter 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) |

## Translate the notation

Watrous orders the Choi operator as output followed by input. With the reference first and output second, write the unnormalized operator as $`\sum_{ij}|i\rangle\langle j|\otimes\mathcal N(|i\rangle\langle j|)`$ and the Choi state as its quotient by the input dimension $`d`$. Supplying half of a normalized maximally entangled state to one call prepares one such Choi state. The other half lives with the tester as a reference. The book's completely bounded trace norm is the project's diamond norm $`\|\cdot\|_\diamond`$. The factor of one half converts it to a distance between channels.

Watrous's tensor permutation operator $`W_\pi`$ acts on repeated copies of one register. The proof uses one permutation for the reference copies and one for the output copies. The reference and output unitary actions are independent, with one unitary on each side held fixed across every call in the experiment. A unitary acting on the Choi reference corresponds to a transposed unitary on the channel input in this convention.

## From the textbook to the result

The textbook supplies the channel, distance and symmetry tools. The [proof](../science/theorem.md) first identifies a qutrit block whose spectrum and marginals are constant while a single coherence can cross the separability boundary. Matched flags turn every local permutation contraction into products of sums over those blocks. Sign flips and relabeling reduce the degree of the polynomial inside each sum. Chebyshev polynomials then give two block lists with exactly the needed power sums in common.

With two flags, let t* denote the separability boundary in the matching variable and let b be the common positive scale. The two lists are $`(t_*-2b,\ t_*)`$ and $`(t_*-b-b\sqrt{3/2},\ t_*-b+b\sqrt{3/2})`$. Both sums equal $`2(t_*-b)`$, while the second list crosses the boundary and its sum of squares is larger by $`b^2`$. A joint permutation orbit of at most seven calls yields a polynomial of degree at most one in this variable, so all such contractions agree. At eight calls, the eighth partial-transpose moment has a nonzero quadratic term. Opposite cycles on the two sides measure this moment. This is the smallest example of the same proof for $`n\geq 2`$ flags.

A causal tester can intervene between calls. Its outcome probability is multilinear in the Choi operators inserted into its slots, so equality of the repeated Choi averages covers that tester as well. The proof closes the gap by giving an invariant measurement with positive advantage at the next order. The [finite-confidence account](../science/bias.md) explains how a positive contrast can remain too small for reliable single-shot discrimination.

The [cycle family](../science/cycle.md) takes a second route to the same operational obstruction. Local phase averaging removes every tensor contribution that cannot wind around the full cycle. Comparing the two constructions isolates the role of unknown bases and shows when a calibrated phase measurement can reach constant confidence.
