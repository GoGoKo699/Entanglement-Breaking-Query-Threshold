# References and related work

## Entanglement-breaking channels

M. Horodecki, P. W. Shor and M. B. Ruskai, *Entanglement Breaking Channels*, Rev. Math. Phys. **15**, 629–641 (2003). The separability of the normalized Choi state, the measure-and-prepare form, and destruction of all input–reference entanglement are equivalent. [Paper](https://arxiv.org/abs/quant-ph/0302031)

G. Chiribella, G. M. D'Ariano and P. Perinotti, *Theoretical framework for quantum networks*, Phys. Rev. A **80**, 022339 (2009). The tester Born rule makes each adaptive outcome linear in the tensor of Choi operators for memoryless calls. We use this established rule to carry a tensor equality over to black-box testers. [Paper](https://doi.org/10.1103/PhysRevA.80.022339)

J. Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018). Chapters 2, 3, 6 and 7 cover the Choi correspondence, channel discrimination, entanglement, and Haar averaging. The [project bridge](../learning/README.md) specifies sections and notation. [Author-hosted manuscript](https://cs.uwaterloo.ca/~watrous/TQI/)

## Low-order channel criteria

S. Shaglel and S. Imai, *Characterizing quantum channels from local-unitary invariants* (2026). Their single-qubit entanglement-breaking criteria use low-order invariants. Our higher-dimensional pair puts a lower bound on the information accessible to any adaptive test, including tests based on invariant statistics. [Preprint](https://arxiv.org/abs/2606.03722)

R. Niwa, Z. M. Rossi, P. Taranto and M. Murao, *Singular value transformation for unknown quantum channels* (2025). This work estimates Liouville singular-value moments from black-box queries and uses realignment as an entanglement-breaking witness. The [cycle family](../science/cycle.md) has identical Liouville singular values on the two promised orbits even though only one is EB. [Preprint](https://arxiv.org/abs/2506.24112)

## Local invariants and copy complexity

L. Zhang and B. Xie, *Bargmann Invariants Are Insufficient for Complete Local-Unitary Orbit Discrimination* (2026), Section V. They give locally maximally mixed and isospectral separable/NPT pairs whose ordinary marginal-word invariants agree at all orders. Our flagged family matches every local permutation-pair contraction below a dimension-growing order, including contractions outside the marginal-word algebra. [Preprint](https://arxiv.org/abs/2609.11090)

B. Mallick, A. Gulati and I. Nechita, *Optimal entanglement criteria from trace invariants* (2026), Section 4. The authors organize the local tensor-permutation invariants into cones of separable inequalities. We use the underlying permutation framework to construct a pair with the same evaluation on the full invariant span to a specified degree. [Preprint](https://arxiv.org/abs/2609.29471)

X.-D. Yu, S. Imai and O. Gühne, *Optimal Entanglement Certification from Moments of the Partial Transpose*, Phys. Rev. Lett. **127**, 060504 (2021). Their partial-transpose moment criteria use a subset of the invariants. We use a single such moment to attain the first distinguishing order, after proving equality for the complete lower-order data. [Paper](https://doi.org/10.1103/PhysRevLett.127.060504)

C. Bădescu and R. O'Donnell, *Lower bounds for testing complete positivity and quantum separability* (2019). This work gives high-confidence copy lower bounds in a trace-distance regime for general state testing. Our exact zero-advantage result has a two-orbit channel promise and a different distance regime. [Preprint](https://arxiv.org/abs/1905.01542)

## Diagonal-unitary symmetry

N. Johnston and O. MacLean, *Pairwise Completely Positive Matrices and Conjugate Local Diagonal Unitary Invariant Quantum States* (2019), connects diagonal-unitary averaging and product decompositions through pairwise complete positivity. [Preprint](https://arxiv.org/abs/1807.06897)

A. Gulati, I. Nechita and S. Singh, *Entanglement in cyclic sign invariant quantum states*, gives structural positivity and separability results for the ambient circulant state class used by the [cycle family](../science/cycle.md). [Preprint](https://arxiv.org/abs/2501.04786)
