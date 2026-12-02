"""Verify the cycle-channel construction using NumPy only."""

from itertools import product
from math import fsum

import numpy as np


def construction(d):
    alpha = np.pi / d
    diagonal = 2 * np.cos(alpha)
    gram = np.zeros((d, d - 2))
    for i in range(d - 2):
        pivot = np.sin((i + 2) * alpha) / np.sin((i + 1) * alpha)
        seam = np.sin(alpha) / np.sin((i + 1) * alpha)
        gram[i, i] = np.sqrt(pivot)
        gram[i + 1, i] = -1 / np.sqrt(pivot)
        gram[d - 1, i] = seam / np.sqrt(pivot)

    signed_cycle = diagonal * np.eye(d) - np.eye(d, k=1) - np.eye(d, k=-1)
    signed_cycle[0, -1] = signed_cycle[-1, 0] = 1
    np.testing.assert_allclose(gram @ gram.T, signed_cycle, atol=5e-13)

    absolute_gram = np.abs(gram) @ np.abs(gram).T
    populations = sum(
        np.roll(absolute_gram, (shift, shift), axis=(0, 1)) for shift in range(d)
    ) / d
    offsets = [diagonal, 1] + [
        4 * np.sin(alpha) / (d * np.sin(k * alpha)) for k in range(2, d - 1)
    ] + [1]
    expected_populations = np.array([np.roll(offsets, i) for i in range(d)])
    np.testing.assert_allclose(populations, expected_populations, atol=5e-13)
    normalizer = float(populations.sum())
    np.testing.assert_allclose(normalizer, d * sum(offsets), atol=5e-13)

    gauge = np.diag(np.exp(-1j * alpha * np.arange(d)))
    gauged_gram = gauge @ gram
    twisted_shift = np.roll(np.eye(d), -1, axis=0)
    expected_twist = diagonal * np.eye(d) - np.exp(1j * alpha) * twisted_shift
    expected_twist -= np.exp(-1j * alpha) * twisted_shift.T
    np.testing.assert_allclose(gauged_gram @ gauged_gram.conj().T, expected_twist, atol=5e-13)
    return populations, normalizer


def choi(populations, edge_factors):
    d = len(populations)
    result = np.diag(populations.ravel()).astype(complex)
    for i, factor in enumerate(edge_factors):
        neighbor = (i + 1) % d
        forward = i * d + neighbor
        reverse = neighbor * d + i
        result[forward, reverse] = -factor
        result[reverse, forward] = -np.conj(factor)
    return result / populations.sum()


def partial_transpose(state, d):
    return state.reshape(d, d, d, d).transpose(0, 3, 2, 1).reshape(d * d, d * d)


def liouville(state, d):
    return d * state.reshape(d, d, d, d).transpose(1, 3, 0, 2).reshape(d * d, d * d)


def stinespring(populations, normalizer, theta):
    d = len(populations)
    p = d / normalizer
    kraus = []
    for i in range(d):
        neighbor = (i + 1) % d
        operator = np.zeros((d, d), dtype=complex)
        operator[neighbor, i] = np.sqrt(p) * np.exp(1j * theta / 2)
        operator[i, neighbor] = -np.sqrt(p) * np.exp(-1j * theta / 2)
        kraus.append(operator)

    for i, j in product(range(d), repeat=2):
        if (j - i) % d in (1, d - 1):
            continue
        operator = np.zeros((d, d))
        operator[j, i] = np.sqrt(p * populations[i, j])
        kraus.append(operator)
    return np.array(kraus)


def check_physical_pair(d):
    populations, normalizer = construction(d)
    p = d / normalizer
    marginal = np.eye(d) / d
    entangled = choi(populations, np.ones(d))
    separable = choi(populations, np.full(d, np.exp(1j * np.pi / d)))
    np.testing.assert_allclose(
        np.linalg.eigvalsh(entangled), np.linalg.eigvalsh(separable), atol=1e-12
    )
    np.testing.assert_allclose(
        np.linalg.svd(liouville(entangled, d), compute_uv=False),
        np.linalg.svd(liouville(separable, d), compute_uv=False),
        atol=1e-12,
    )
    for state in (entangled, separable):
        assert np.linalg.eigvalsh(state)[0] >= -1e-12
        tensor = state.reshape(d, d, d, d)
        np.testing.assert_allclose(np.trace(tensor, axis1=0, axis2=2), marginal, atol=1e-12)
        np.testing.assert_allclose(np.trace(tensor, axis1=1, axis2=3), marginal, atol=1e-12)

    separable_pt = np.linalg.eigvalsh(partial_transpose(separable, d))
    entangled_pt = np.linalg.eigvalsh(partial_transpose(entangled, d))
    assert separable_pt[0] >= -1e-12 and entangled_pt[0] < 0
    left, right = normalizer * entangled_pt, normalizer * separable_pt
    for k in range(1, d + 1):
        change = fsum(left**k) - fsum(right**k)
        target = 0 if k < d else (-1) ** d * 4 * d
        np.testing.assert_allclose(change, target, atol=2e-9)

    omega = np.eye(d).ravel() / np.sqrt(d)
    bound = p * (1 - np.cos(np.pi / d))
    for phi in (0, 0.73, np.pi - 0.01):
        state = choi(populations, np.full(d, np.exp(1j * phi / d)))
        weight = (1 + np.sin(phi / d) / np.sin(np.pi / d)) / 2
        clipped = weight * separable + (1 - weight) * separable.conj()
        delta = p * (np.cos(phi / d) - np.cos(np.pi / d))
        witness_lower = -d * np.vdot(omega, partial_transpose(state, d) @ omega).real / 2
        np.testing.assert_allclose(witness_lower, delta, atol=1e-12)
        eigenvalues, eigenvectors = np.linalg.eigh(d * (state - clipped))
        absolute_difference = (eigenvectors * np.abs(eigenvalues)) @ eigenvectors.conj().T
        dual_upper = np.trace(absolute_difference.reshape(d, d, d, d), axis1=1, axis2=3)
        np.testing.assert_allclose(dual_upper, 2 * delta * np.eye(d), atol=1e-12)

    v0 = stinespring(populations, normalizer, 0)
    v1 = stinespring(populations, normalizer, np.pi / d)
    for operators, state in ((v0, entangled), (v1, separable)):
        vectors = operators.transpose(0, 2, 1).reshape(-1, d * d)
        np.testing.assert_allclose(vectors.T @ vectors.conj() / d, state, atol=1e-12)
    overlap = np.einsum("kji,kjl->il", v0.conj(), v1)
    expected = 1 - 2 * p + 2 * p * np.cos(np.pi / (2 * d))
    np.testing.assert_allclose(overlap, expected * np.eye(d), atol=1e-12)
    print(f"d={d}: spectrum, moment threshold, EB distance and Kraus checks passed, gap {bound:.8f}")


def check_three_level_sign_twirl():
    d = 3
    populations, normalizer = construction(d)
    averages = {sign: [None] * d for sign in (-1, 1)}
    for signs in product((-1, 1), repeat=d):
        state = choi(populations, signs)
        power = state
        parity = int(np.prod(signs))
        for k in range(d):
            if averages[parity][k] is None:
                averages[parity][k] = np.zeros_like(power)
            averages[parity][k] += power / (2 ** (d - 1))
            if k + 1 < d:
                power = np.kron(power, state)
    for k in range(d - 1):
        np.testing.assert_allclose(averages[1][k], averages[-1][k], atol=1e-14)
    first_difference = averages[1][-1] - averages[-1][-1]
    np.testing.assert_allclose(np.max(np.abs(first_difference)), 2 / normalizer**d, atol=1e-14)
    print("d=3: direct full tensor averages agree at orders 1 and 2 and split at order 3")


if __name__ == "__main__":
    for dimension in (3, 4, 5, 6, 8):
        check_physical_pair(dimension)
    check_three_level_sign_twirl()
