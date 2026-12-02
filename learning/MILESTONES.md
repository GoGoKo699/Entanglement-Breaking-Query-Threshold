# Project understanding map

This map has 12 background milestones and 18 narrative milestones. The background connects one reference-assisted channel call to the information available under fixed unknown frames. The narrative follows a qutrit block to an exact all-tester threshold and relates the physical entanglement-breaking gap to the separate finite-confidence question.

[Textbook bridge](README.md) · [Operational model](../science/model.md) · [Project proof](../science/theorem.md)

| Phase | Milestones | Focus |
| --- | --- | --- |
| Background | [M01](#m01-channels-with-a-reference)–[M06](#m06-half-diamond-distance) | Choi states, separability and distance |
| Background | [M07](#m07-controlled-query-circuits)–[M12](#m12-the-operational-question) | Causal queries, hidden frames and polynomial tests |
| Narrative | [M13](#m13-qutrit-coherences)–[M20](#m20-equality-of-the-full-averages) | Explicit channel pair and equality of averaged tensors |
| Narrative | [M21](#m21-adaptive-channel-converse)–[M25](#m25-a-matching-distance-certificate) | All-tester converse, first readout and exact distance |
| Narrative | [M26](#m26-visibility-at-the-first-informative-order)–[M30](#m30-the-complete-query-threshold) | Signal size, verification and scope |

## Background

### M01 Channels with a reference

**Central question.** What does one use of the device expose?

**Understanding target.** Describe a channel call on one subsystem while the tester retains a reference and any private memory.

**Prerequisites.** None.

**Conceptual connection.** The retained reference makes entanglement preservation a meaningful property of a single device.

**Sources.** [Watrous Ch. 2](README.md#textbook-bridge) · [Model](../science/model.md)

### M02 Choi state normalization

**Central question.** How can a single bipartite state represent the whole map?

**Understanding target.** Reconstruct a channel from its Choi operator and track the factor $`d`$ relating that operator to the state prepared with a normalized entangled probe.

**Prerequisites.** [M01](#m01-channels-with-a-reference).

**Conceptual connection.** The state-copy and active-query arguments use different normalizations of the same operator.

**Sources.** [Watrous §2.2.2](README.md#textbook-bridge) · [Model](../science/model.md)

### M03 Two marginal tests

**Central question.** Which reductions express trace preservation and unitality?

**Understanding target.** Read the two maximally mixed reductions in the reference-first convention and identify which condition they enforce separately.

**Prerequisites.** [M02](#m02-choi-state-normalization).

**Conceptual connection.** The candidate states give physical channels because the two reductions have the required values in every block.

**Sources.** [Watrous §§2.1.3, 2.2.2](README.md#textbook-bridge) · [Model](../science/model.md)

### M04 Separable Choi operators

**Central question.** Why does Choi separability characterize entanglement breaking?

**Understanding target.** Connect a product decomposition of the Choi state to a measure-and-prepare map and test the converse with a maximally entangled input.

**Prerequisites.** [M01](#m01-channels-with-a-reference), [M02](#m02-choi-state-normalization), [M03](#m03-two-marginal-tests).

**Conceptual connection.** The channel hypothesis becomes a claim about the geometry of a bipartite state.

**Sources.** [Watrous §6.1.1 and Ex. 6.1](README.md#textbook-bridge) · [Model](../science/model.md) · [Theorem](../science/theorem.md)

### M05 Partial transpose and witnesses

**Central question.** How does a negative eigenvalue certify entanglement?

**Understanding target.** Move a rank-one projector through the partial transpose in a trace pairing to obtain a witness with nonnegative expectation on all separable states.

**Prerequisites.** [M04](#m04-separable-choi-operators).

**Conceptual connection.** The same negative eigenvector later yields a distance bound when chosen on one flag.

**Sources.** [Watrous §6.2.3](README.md#textbook-bridge) · [Theorem](../science/theorem.md)

### M06 Half diamond distance

**Central question.** How far is a channel from the entanglement-breaking set?

**Understanding target.** Explain the factor one half, the optimization over reference-assisted inputs and the separate infimum over entanglement-breaking comparator channels.

**Prerequisites.** [M02](#m02-choi-state-normalization), [M04](#m04-separable-choi-operators), [M05](#m05-partial-transpose-and-witnesses).

**Conceptual connection.** A witness lower bound and an explicit nearby channel can meet in this distance.

**Sources.** [Watrous §§3.3.2–3.3.3](README.md#textbook-bridge) · [Theorem](../science/theorem.md)

### M07 Controlled query circuits

**Central question.** What can the tester do between calls?

**Understanding target.** Write a causal circuit with an arbitrary initial ancilla, intermediate channels and final outcomes. Include classically adaptive controls using retained outcome registers.

**Prerequisites.** [M01](#m01-channels-with-a-reference), [M02](#m02-choi-state-normalization).

**Conceptual connection.** This circuit model includes active testing strategies beyond measurements of Choi states.

**Sources.** [Watrous §§2.2, 2.3](README.md#textbook-bridge) · [Model](../science/model.md)

### M08 Frames fixed across calls

**Central question.** Which objects can the tester calibrate?

**Understanding target.** Translate unknown input and output unitaries into independent local conjugations of Choi states. Hold both unitaries fixed across every counted call.

**Prerequisites.** [M02](#m02-choi-state-normalization), [M07](#m07-controlled-query-circuits).

**Conceptual connection.** The nuisance-orbit promise still applies when a tester uses early calls to learn a frame.

**Sources.** [Watrous §2.2.2](README.md#textbook-bridge) · [Model](../science/model.md)

### M09 A prior for a minimax bound

**Central question.** Why can Haar averaging prove a worst-case limit?

**Understanding target.** Draw independent Haar input and output unitaries once per experiment. Average outcome laws while retaining conditional tensor powers at fixed frames.

**Prerequisites.** [M07](#m07-controlled-query-circuits), [M08](#m08-frames-fixed-across-calls).

**Conceptual connection.** Equal averaged laws make guessing optimal under the symmetric prior and force a worst-case obstruction.

**Sources.** [Watrous §§3.1.1, 7.2.1](README.md#textbook-bridge) · [Model](../science/model.md) · [Theorem](../science/theorem.md)

### M10 Tensor permutations

**Central question.** Which observables commute with the unknown frames?

**Understanding target.** Identify the span of copy permutations as the commutant on one side and use independent permutations on the two sides.

**Prerequisites.** [M08](#m08-frames-fixed-across-calls), [M09](#m09-a-prior-for-a-minimax-bound).

**Conceptual connection.** A spanning set suffices even when its operators are linearly dependent at the chosen dimension and copy count.

**Sources.** [Watrous §§7.1.1–7.1.2](README.md#textbook-bridge) · [Theorem](../science/theorem.md)

### M11 Polynomial tests of a multiset

**Central question.** What can different block lists have exactly in common?

**Understanding target.** Use Newton identities to relate monic coefficients to power sums. Explain a constant-term perturbation and a common affine change of variable.

**Prerequisites.** [M10](#m10-tensor-permutations).

**Conceptual connection.** This algebra produces exact equality for all low-degree contractions at once.

**Sources.** [Theorem](../science/theorem.md)

### M12 The operational question

**Central question.** What result pins down the first detectable query count?

**Understanding target.** Combine a physically separated two-orbit promise, equality of tester laws below a candidate count and one experiment with positive advantage at that count.

**Prerequisites.** [M03](#m03-two-marginal-tests), [M06](#m06-half-diamond-distance), [M07](#m07-controlled-query-circuits), [M09](#m09-a-prior-for-a-minimax-bound), [M10](#m10-tensor-permutations), [M11](#m11-polynomial-tests-of-a-multiset).

**Conceptual connection.** This target leaves room for a separate analysis of the number of calls needed for reliable decisions.

**Sources.** [Model](../science/model.md) · [Finite confidence](../science/bias.md)

## Narrative

### M13 Qutrit coherences

**Central question.** How can one qutrit-pair block change its correlations while keeping its spectrum?

**Understanding target.** Reorganize the block into a three-dimensional coherence sector and six diagonal entries. Relate isospectrality to the constant sum of squared coherence amplitudes.

**Prerequisites.** [M02](#m02-choi-state-normalization), [M03](#m03-two-marginal-tests), [M12](#m12-the-operational-question).

**Conceptual connection.** Both sides of the channel promise start from blocks with identical local reductions.

**Sources.** [Theorem](../science/theorem.md)

### M14 Exact separability of a block

**Central question.** What certifies separability at the PPT boundary?

**Understanding target.** Read the off-diagonal partial-transpose eigenvalue pairs. Decompose the block into phase-averaged product operators and a positive diagonal remainder.

**Prerequisites.** [M04](#m04-separable-choi-operators), [M05](#m05-partial-transpose-and-witnesses), [M13](#m13-qutrit-coherences).

**Conceptual connection.** The block calculation establishes the two promise labels without requiring PPT sufficiency in the full state space.

**Sources.** [Theorem](../science/theorem.md)

### M15 Matched flags

**Central question.** What do the flags buy when their basis is hidden?

**Understanding target.** Assemble qutrit-pair blocks in orthogonal matched flags with equal weights. Derive the maximally mixed reduction on $`3n`$ levels on each side.

**Prerequisites.** [M03](#m03-two-marginal-tests), [M13](#m13-qutrit-coherences), [M14](#m14-exact-separability-of-a-block).

**Conceptual connection.** The flags organize symmetry contractions without giving the tester a supplied classical label.

**Sources.** [Theorem](../science/theorem.md)

### M16 The two Chebyshev lists

**Central question.** How do two power-sum-matched lists land on opposite sides of the boundary?

**Understanding target.** Use two levels of the same Chebyshev polynomial, a common shift and scale and the explicit largest roots. Identify the offending block and the first unmatched power sum.

**Prerequisites.** [M11](#m11-polynomial-tests-of-a-multiset), [M14](#m14-exact-separability-of-a-block), [M15](#m15-matched-flags).

**Conceptual connection.** The promise lies at a controlled distance from a physical separability crossing.

**Sources.** [Theorem](../science/theorem.md)

### M17 Flag orbit factorization

**Central question.** Why does a permutation contraction separate into sums over blocks?

**Understanding target.** Expand a contraction for one reference and one output permutation. Follow the flag equalities on every joint orbit and sum over a single block index per orbit.

**Prerequisites.** [M10](#m10-tensor-permutations), [M15](#m15-matched-flags).

**Conceptual connection.** The invariant reduces to block polynomials indexed by the sizes of the joint orbits.

**Sources.** [Theorem](../science/theorem.md)

### M18 Sign symmetries

**Central question.** Why do individual coherences enter only through their squares?

**Understanding target.** Flip the sign of either coherence by a diagonal qutrit unitary and use invariance to conclude that both powers are even.

**Prerequisites.** [M13](#m13-qutrit-coherences), [M17](#m17-flag-orbit-factorization).

**Conceptual connection.** Each power of a squared coherence accounts for two copies of the linear block.

**Sources.** [Theorem](../science/theorem.md)

### M19 Exchange symmetry

**Central question.** Where does the factor of four in the threshold come from?

**Understanding target.** Exchange the two coherences by a local relabeling. After squaring, express the exchange-invariant block polynomial in $`t=(a-1/2)^2`$ and obtain the degree bound per orbit.

**Prerequisites.** [M16](#m16-the-two-chebyshev-lists), [M18](#m18-sign-symmetries).

**Conceptual connection.** Sign and exchange symmetries together require four copies per power of the matched variable.

**Sources.** [Theorem](../science/theorem.md)

### M20 Equality of the full averages

**Central question.** How do matching scalar sums determine an entire Choi tensor?

**Understanding target.** Apply power-sum agreement on each orbit for fewer than $`4n`$ copies. Use the two-sided permutation span to conclude equality of the Haar-averaged operators.

**Prerequisites.** [M10](#m10-tensor-permutations), [M16](#m16-the-two-chebyshev-lists), [M17](#m17-flag-orbit-factorization), [M19](#m19-exchange-symmetry).

**Conceptual connection.** The equality covers all invariant contractions, including correlations across reference and output.

**Sources.** [Theorem](../science/theorem.md)

### M21 Adaptive channel converse

**Central question.** Can interleaved controls escape equality of repeated Choi averages?

**Understanding target.** Write the outcome probability as a multilinear function of the Choi operators in the query slots and apply the averaged equality with the same channel in all slots.

**Prerequisites.** [M07](#m07-controlled-query-circuits), [M09](#m09-a-prior-for-a-minimax-bound), [M20](#m20-equality-of-the-full-averages).

**Conceptual connection.** The argument charges adaptive calibration calls and still permits arbitrary intermediate controls.

**Sources.** [Model](../science/model.md) · [Theorem](../science/theorem.md)

### M22 Opposite cycles

**Central question.** How can a tester read a partial-transpose moment physically?

**Understanding target.** Trace the tensor indices of forward and reverse cycles on the two sides and take the Hermitian part. Connect its norm bound to a binary effect.

**Prerequisites.** [M05](#m05-partial-transpose-and-witnesses), [M10](#m10-tensor-permutations), [M21](#m21-adaptive-channel-converse).

**Conceptual connection.** An observable on Choi states measures the moment of the formal partial transpose.

**Sources.** [Theorem](../science/theorem.md)

### M23 Sharp onset

**Central question.** Why does the first available order separate the channels?

**Understanding target.** Use the block partial-transpose spectrum to isolate the highest-power term at $`4n`$ copies. Center a binary effect between the distinct means.

**Prerequisites.** [M16](#m16-the-two-chebyshev-lists), [M19](#m19-exchange-symmetry), [M21](#m21-adaptive-channel-converse), [M22](#m22-opposite-cycles).

**Conceptual connection.** The converse and a frame-independent test agree on the first informative query count.

**Sources.** [Theorem](../science/theorem.md)

### M24 A nearby breaking channel

**Central question.** How can the offending coherence be removed without changing the marginals?

**Understanding target.** Clip it to the block's separability boundary. Track the channel difference with its single surviving off-diagonal input pair.

**Prerequisites.** [M06](#m06-half-diamond-distance), [M14](#m14-exact-separability-of-a-block), [M16](#m16-the-two-chebyshev-lists).

**Conceptual connection.** The clipped channel supplies an explicit upper bound on the distance to the entanglement-breaking set.

**Sources.** [Theorem](../science/theorem.md)

### M25 A matching distance certificate

**Central question.** Why is the clipped channel as close as any entanglement-breaking channel?

**Understanding target.** Use a maximally entangled two-level probe on the offending flag and an antisymmetric partial-transpose witness. Compare its lower bound with a trace norm bound for arbitrary pure inputs.

**Prerequisites.** [M05](#m05-partial-transpose-and-witnesses), [M06](#m06-half-diamond-distance), [M24](#m24-a-nearby-breaking-channel).

**Conceptual connection.** The bounds give an exact half-diamond gap of order $`n^{-2}`$ even though the normalized Choi probe averages over flags.

**Sources.** [Theorem](../science/theorem.md)

### M26 Visibility at the first informative order

**Central question.** How much contrast does the cycle measurement deliver?

**Understanding target.** Read the first moment difference, follow its dependence on the Choi normalization and relate the resulting bias to statistical precision.

**Prerequisites.** [M22](#m22-opposite-cycles), [M23](#m23-sharp-onset).

**Conceptual connection.** The formula lets a reader estimate the practical cost of resolving the first signal.

**Sources.** [Finite confidence](../science/bias.md)

### M27 The cost of reliable confidence

**Central question.** Why is detection onset only one part of the testing problem?

**Understanding target.** Understand how nearby channels on shared support can be simulated with nearby classical coin biases and bound adaptive success using the coin record.

**Prerequisites.** [M07](#m07-controlled-query-circuits), [M25](#m25-a-matching-distance-certificate), [M26](#m26-visibility-at-the-first-informative-order).

**Conceptual connection.** This finite-confidence bound permits basis calibration and charges every query used for the final decision.

**Sources.** [Finite confidence](../science/bias.md)

### M28 What the finite checks establish

**Central question.** How can numerical evidence probe the argument?

**Understanding target.** Reproduce sampled permutation contractions, spectra, root crossings and the first nonzero moment at tested dimensions. Relate tolerances to the algebraic equalities and exact nonzero contrast.

**Prerequisites.** [M16](#m16-the-two-chebyshev-lists), [M20](#m20-equality-of-the-full-averages), [M23](#m23-sharp-onset), [M25](#m25-a-matching-distance-certificate).

**Conceptual connection.** The finite checks complement the analytical quantifiers over every dimension and every tester.

**Sources.** [Verification](../verification/README.md)

### M29 A cycle gives a second mechanism

**Central question.** How can another channel family hide entanglement without matching block power sums?

**Understanding target.** Connect phase averaging to conservation of the signed number of times each edge occurs. Explain why a first winding around the cycle needs one factor per edge, and how supplied basis labels enable a different finite-confidence test.

**Prerequisites.** [M19](#m19-exchange-symmetry), [M21](#m21-adaptive-channel-converse), [M22](#m22-opposite-cycles), [M27](#m27-the-cost-of-reliable-confidence).

**Conceptual connection.** Both constructions make the full averaged Choi tensors agree. One uses block symmetries and Chebyshev roots. The other hides a cycle phase while matching the entire Liouville singular spectrum.

**Sources.** [Cycle family](../science/cycle.md) · [Related work](../references/RELATED_WORK.md)

### M30 The complete query threshold

**Central question.** How do physical separation, frame uncertainty and discrimination fit together?

**Understanding target.** Reconstruct the two-orbit channel promise, the exact $`4n`$ first-signal threshold, the $`n^{-2}`$ half-diamond gap and the remaining finite-confidence question. Compare this account with the cycle family under each stated frame assumption.

**Prerequisites.** [M12](#m12-the-operational-question), [M21](#m21-adaptive-channel-converse), [M23](#m23-sharp-onset), [M25](#m25-a-matching-distance-certificate), [M26](#m26-visibility-at-the-first-informative-order), [M27](#m27-the-cost-of-reliable-confidence), [M28](#m28-what-the-finite-checks-establish), [M29](#m29-a-cycle-gives-a-second-mechanism).

**Conceptual connection.** The synthesis specifies which channels, admissible controls and notions of separation the result covers.

**Sources.** [Theorem](../science/theorem.md) · [Finite confidence](../science/bias.md)

