"""Definitions in arXiv:2609.13764v1. Occurrences are tuples of 1-based positions."""

from bisect import bisect_left
from itertools import combinations, permutations, product


def symmetric_group(n):
    if n < 0:
        raise ValueError("permutation size must be nonnegative")
    return permutations(range(1, n + 1))


def require_permutation(word):
    if sorted(word) != list(range(1, len(word) + 1)):
        raise ValueError(f"expected a permutation of [n], got {word}")


def plot(word):
    return tuple(enumerate(word, 1))


def values(word, positions):
    return tuple(word[i - 1] for i in positions)


def standardize(word):
    ranks = {value: rank for rank, value in enumerate(sorted(word), 1)}
    if len(ranks) != len(word):
        raise ValueError("standardization requires distinct letters")
    return tuple(ranks[value] for value in word)


def classical_occurrences(word, pattern):
    for positions in combinations(range(1, len(word) + 1), len(pattern)):
        if standardize(values(word, positions)) == pattern:
            yield positions


def mesh_occurrences(word, pattern, shading):
    """Cell (a,b) has a selected indices to its left and b selected values below."""
    for positions in classical_occurrences(word, pattern):
        if respects_shading(word, positions, shading):
            yield positions


def respects_shading(word, positions, shading):
    heights = sorted(values(word, positions))
    return all(
        (bisect_left(positions, j), bisect_left(heights, value)) not in shading
        for j, value in plot(word) if j not in positions
    )


def boxed_cells(pattern):
    return frozenset(product(range(1, len(pattern)), repeat=2))


def blockers(word, positions):
    selected = values(word, positions)
    low, high = min(selected), max(selected)
    return tuple(
        j for j in range(positions[0] + 1, positions[-1])
        if j not in positions and low < word[j - 1] < high
    )


def boxed_selections(word, k):
    if k < 1:
        raise ValueError("a bounding rectangle requires a nonempty pattern")
    for positions in combinations(range(1, len(word) + 1), k):
        if not blockers(word, positions):
            yield positions, standardize(values(word, positions))


def boxed_occurrences(word, pattern):
    return (positions for positions, order in boxed_selections(word, len(pattern))
            if order == pattern)


def avoids_box(word, pattern):
    return next(boxed_occurrences(word, pattern), None) is None


def strict_interleaving(pi, rho):
    require_permutation(pi)
    require_permutation(rho)
    if not pi or len(rho) != len(pi) - 1:
        raise ValueError("strict interleaving requires m >= 1 and len(rho) = m - 1")
    word = [0] * (2 * len(pi) - 1)
    word[::2] = [2 * x - 1 for x in pi]
    word[1::2] = [2 * x for x in rho]
    return tuple(word)


def recover_input(word):
    require_permutation(word)
    if len(word) % 2 != 1 or any((i - x) % 2 for i, x in plot(word)):
        raise ValueError("expected a strict interleaving")
    return tuple((x + 1) // 2 for x in word[::2])


def restrict_values(word, low, high):
    return tuple((j, x) for j, x in plot(word) if low <= x <= high)


def interval_factors(word):
    """Theorem 3.2(ii), retaining original positions to identify repeated witnesses."""
    for low in range(1, len(word) + 1):
        for high in range(low, len(word) + 1):
            restricted = restrict_values(word, low, high)
            for start in range(len(restricted)):
                for end in range(start + 1, len(restricted) + 1):
                    factor = restricted[start:end]
                    positions, letters = zip(*factor)
                    # Independent rank calculation for this side of the comparison.
                    ordered = sorted(letters)
                    pattern = tuple(1 + ordered.index(x) for x in letters)
                    yield positions, pattern
