# Entanglement-Breaking Query Threshold

**How many times must we use a quantum channel before we can tell whether it breaks entanglement, if its input and output bases are unknown?** For an explicit pair of unital channels in dimension $`d=3n`$, the first nonzero worst-case advantage occurs at exactly $`4n`$ calls. The bases stay fixed throughout the experiment. The lower bound permits an adaptive tester with arbitrary quantum memory.

The channels have identical normalized Choi spectra and maximally mixed Choi marginals. One is entanglement breaking. The other is at half-diamond distance $`\Theta(n^{-2})`$ from the set of all entanglement-breaking channels.

| Query budget | What can be learned on this promise? |
|---|---|
| $`k\lt 4n`$ | The optimal worst-case success probability is $`1/2`$. |
| $`k=4n`$ | A collective measurement on Choi states gives strictly positive advantage. Every adaptive test still has exponentially small advantage. |
| Constant-confidence testing | The pair requires $`\Omega(n^2)`$ calls even when the bases are supplied. The required number with arbitrary unknown bases remains open. |

The proof organizes local-unitary invariants by the orbits of two permutations. A matched classical label in each Choi block restricts each orbit to one block. Symmetries within a block force the invariants to depend on power sums of one block parameter. Two lists of Chebyshev roots match the relevant sums while placing exactly one block on the entangled side of its separability threshold.

At the first informative order, send half of a maximally entangled pair through each call. Retain the untouched halves and measure the Hermitian part of a cyclic permutation on the references tensored with the inverse cycle on the outputs. The resulting mean is the partial-transpose moment of order $`4n`$. The observable is independent of the unknown bases and uses one channel call for each Choi state.

## Read the science

| To inspect | Read |
|---|---|
| The black-box promise, permitted tests, and charged queries | [Model](science/model.md) |
| Physical channel pair, exact threshold, and distance to entanglement breaking | [Theorem and proof](science/theorem.md) |
| First observable contrast and constant-confidence lower bound | [Distinguishing advantage](science/bias.md) |
| An independent cycle construction and calibrated testing | [Cycle family](science/cycle.md) |
| Prior invariant criteria and channel testing | [Related work](references/RELATED_WORK.md) |

## Learn the project

The [Watrous bridge](learning/README.md) connects the project to John Watrous's *The Theory of Quantum Information*. The [30-milestone map](learning/MILESTONES.md) follows the argument from Choi normalization and adversarial frames through the query threshold and statistical bounds. The [LLM reading guide](llms.txt) gives direct routes to the technical sources.

## Reproduce the checks

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

The [verification notes](verification/README.md) describe the checks and what the analytical proofs establish for general dimensions.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
