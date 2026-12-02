# Model and query accounting

An entanglement-breaking (EB) channel produces a separable joint state when applied to one part of any input with a reference. Equivalently, its normalized Choi state is separable across the reference and output. This equivalence is due to [Horodecki, Shor and Ruskai](../references/RELATED_WORK.md#entanglement-breaking-channels). The testing promise here gives the tester two explicitly described channel families, one EB and one whose Choi state has a negative partial transpose. It guarantees membership in one of those two families.

## Black-box experiment

For each hypothesis $`h\in\{0,1\}`$, the realized channel is

```math
\mathcal C_{h,U,V}=\operatorname{Ad}_{V}\circ\mathcal C_h\circ\operatorname{Ad}_{U^{\mathsf T}},
\qquad \operatorname{Ad}_W(X)=WXW^\dagger .
```

The unitaries $`U,V\in\mathrm U(d)`$ are unknown and may be arbitrary. They hold fixed across every call in the decision experiment. The transpose convention implements local conjugation by $`U\otimes V`$ on the normalized Choi state

```math
\rho_h=(\operatorname{id}\otimes\mathcal C_h)(|\Phi_d\rangle\langle\Phi_d|),
\qquad |\Phi_d\rangle=d^{-1/2}\sum_{i=1}^d |ii\rangle .
```

The **first** Choi register is the reference and the second is the output. The unnormalized Choi operator is $`J_h=d\rho_h`$. Both marginals are $`I_d/d`$ in the constructions, so the channels are trace preserving and unital. Choi spectra and the half-diamond distance to EB are invariant under these basis changes. Partial transpose $`\Gamma`$ acts on the output register. It changes covariantly under $`U\otimes\overline V`$, so the spectrum of $`\rho_h^\Gamma`$ is invariant.

The resource is an ordinary forward use of this memoryless channel. A tester can prepare any joint input and reference, keep arbitrary coherent memory, choose subsequent inputs using prior observations, and make a final joint decision. Every use, including any used to try to calibrate the bases, counts. The box supplies its output register. The block labels in the Choi construction have no separate classical output, and the tester receives neither frame labels nor an environment register. A tester that uses several smaller experiments under the same unknown frames counts all the calls toward its total budget.

## Worst-case success

For a binary tester $`T`$, define its guaranteed success as the lesser of the success probabilities over the two hypotheses and all allowed frames. The best guaranteed advantage with at most $`k`$ calls is

```math
A_k=\sup_T\inf_{h,U,V}\Pr_T(\widehat h=h\mid h,U,V)-\frac12 .
```

Independent Haar averaging of $`U`$ and $`V`$ gives a prior for a lower bound on worst-case success. It models one draw of each frame for the entire experiment. Thus equality of the averaged tensor powers suffices to show $`A_k=0`$. It can hold even when the tensor powers of particular aligned representatives differ.

The first nonzero $`A_k`$ is the **query threshold**. To achieve constant-confidence discrimination, require $`A_k\ge1/6`$, for example. A positive signal at the threshold can be much smaller. The [distinguishing-advantage analysis](bias.md) treats these resources separately.

The half-diamond distance to the full EB set is

```math
d_{\rm EB}(\mathcal C)=
\inf_{\mathcal E\in\mathrm{EB}}\frac12\|\mathcal C-\mathcal E\|_\diamond .
```

The test is for the promised pair of orbits. The distance states how far its entangled side lies from *any* EB channel and does not furnish a universal test for every channel at that distance.
