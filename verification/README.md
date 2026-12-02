# Verification

Run the finite checks from the repository root with Python 3.10 or later.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/run_all.py
```

- [Flagged qutrit checks](check_qutrit_pair.py) verify symbolic coefficient agreement of the two monic Chebyshev polynomials for flag counts 2 through 12. At 120-digit precision they check power-sum agreement, the unique threshold crossing, and the first nonzero partial-transpose contrast. Dense block calculations check global and marginal spectra. For two flags, 101 deterministic permutation-pair contractions check the orbit formula through order seven.
- [Cycle checks](check_cycle.py) reproduce Choi positivity, maximally mixed marginals, Choi and Liouville singular spectra, Gram factorization, the first partial-transpose contrast, the exact distance certificates, and the Stinespring-overlap identity in dimensions 3, 4, 5, 6 and 8. They also enumerate the full sign averages in dimension 3 through the first separating order.

The [flagged theorem](../science/theorem.md) proves equality for every permutation pair at every order below the threshold. Its application to adaptive channel testers uses multilinearity in the Choi operators. The [cycle proof](../science/cycle.md) gives a separate sign-parity argument. These are analytical results. The checks reproduce specified finite instances and use high precision or floating-point matrix arithmetic where indicated.
