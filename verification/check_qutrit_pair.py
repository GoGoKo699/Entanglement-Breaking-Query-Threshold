from itertools import permutations
import random

import mpmath as mp
import numpy as np
import sympy as sp


mp.mp.dps = 120
s = mp.mpf(15) / 93
q = mp.mpf(8) / 93
r = mp.mpf(10) / 93
threshold = mp.mpf(49) / 2500
width = threshold / 4


def nodes(n, level):
    theta = mp.acos(level)
    center_scale = mp.cos(mp.pi / (2 * n))
    return [
        threshold - width + width * mp.cos(
            (j * mp.pi + (theta if j % 2 == 0 else mp.pi - theta)) / n
        ) / center_scale
        for j in range(n)
    ]


def block(t):
    a = mp.mpf('0.5') + mp.sqrt(t)
    diagonal = np.array([float(s if i == j else q) for i in range(3) for j in range(3)])
    tau = np.diag(diagonal)
    tau[0, 4] = tau[4, 0] = float(r * mp.sqrt(a))
    tau[0, 8] = tau[8, 0] = float(r * mp.sqrt(1 - a))
    return tau


def pt_moment(t, order):
    a = mp.mpf('0.5') + mp.sqrt(t)
    c1, c2 = r * mp.sqrt(a), r * mp.sqrt(1 - a)
    return 3*s**order + 2*q**order + sum(
        x**order for x in (q+c1, q-c1, q+c2, q-c2)
    )


def orbit_parts(p, q):
    unused = set(range(len(p)))
    inverse = [tuple(x.index(i) for i in range(len(p))) for x in (p, q)]
    while unused:
        orbit = {unused.pop()}
        while True:
            closed = orbit | {perm[i] for i in orbit for perm in (p, q, *inverse)}
            if closed == orbit:
                break
            orbit = closed
        unused.difference_update(orbit)
        yield sorted(orbit)


def contraction(tau, p, q):
    m = len(p)
    args = []
    for i in range(m):
        args.extend((tau.reshape((3, 3, 3, 3)), [i, m+i, p[i], m+q[i]]))
    return float(np.einsum(*args, [], optimize='greedy'))


def flagged_contraction(taus, p, q):
    result = len(taus)**(-len(p))
    for orbit in orbit_parts(p, q):
        local_p = tuple(orbit.index(p[i]) for i in orbit)
        local_q = tuple(orbit.index(q[i]) for i in orbit)
        result *= sum(contraction(tau, local_p, local_q) for tau in taus)
    return result


x = sp.Symbol('x')
for n in range(2, 13):
    polys = [sp.Poly(sp.chebyshevt(n, x)-c, x).monic() for c in (0, sp.Rational(1, 2))]
    assert polys[0].all_coeffs()[:-1] == polys[1].all_coeffs()[:-1]
    no, yes = nodes(n, mp.mpf(0)), nodes(n, mp.mpf('0.5'))
    assert abs(max(no) - threshold) < mp.mpf('1e-110')
    assert sum(t > threshold for t in yes) == 1
    assert min(no + yes) > 0
    for j in range(1, n):
        assert abs(sum(t**j for t in no) - sum(t**j for t in yes)) < mp.mpf('1e-110')
    first_difference = (sum(pt_moment(t, 4*n) for t in yes) -
                        sum(pt_moment(t, 4*n) for t in no)) / mp.mpf(n)**(4*n)
    predicted = 4*r**(4*n) * (sum(t**n for t in yes)-sum(t**n for t in no)) / mp.mpf(n)**(4*n)
    assert predicted != 0 and abs((first_difference - predicted) / predicted) < mp.mpf('1e-60')
    for t in no + yes:
        check = block(t)
        assert np.allclose(np.linalg.eigvalsh(check), sorted([float(s-r), float(s), float(s+r)] + [float(q)]*6), atol=1e-14)
        assert np.allclose(np.trace(check.reshape(3,3,3,3), axis1=1, axis2=3), np.eye(3)/3, atol=1e-14)
        assert np.allclose(np.trace(check.reshape(3,3,3,3), axis1=0, axis2=2), np.eye(3)/3, atol=1e-14)

rng = random.Random(20261202)
no, yes = [[block(t) for t in nodes(2, mp.mpf(c))] for c in ('0', '0.5')]
checked = 0
for m in range(1, 8):
    all_perms = list(permutations(range(m)))
    pairs = [(p, q_) for p in all_perms for q_ in all_perms] if m <= 3 else [
        (rng.choice(all_perms), rng.choice(all_perms)) for _ in range(15)
    ]
    for p, q_ in pairs:
        assert abs(flagged_contraction(no, p, q_) - flagged_contraction(yes, p, q_)) < 1e-13
        checked += 1

print('Verified n=2..12: Newton matches, crossing, both marginals, spectra, first nonzero PT-moment differences.')
print(f'Verified {checked} flagged permutation-pair contractions through 7 copies for n=2.')
