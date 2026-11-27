"""Direct even-word constructions. None consults an avoidance test or a witness table."""

from common import inverse, standardize


def rotate(word, k):
    if not word:
        return ()
    k %= len(word)
    return word[k:] + word[:k]


def complement(word):
    return tuple(len(word) + 1 - x for x in word)


def transforms(word):
    for name, w in (("identity", word), ("inverse", inverse(word))):
        yield name, w
        yield name + ".reverse", w[::-1]
        comp = complement(w)
        yield name + ".complement", comp
        yield name + ".reverse_complement", comp[::-1]
    for k in range(1, 7):
        yield f"rotate_left_{k}", rotate(word, k)
    yield "rotate_right_1", rotate(word, -1)


def gap_ranks(keys):
    order = sorted(range(len(keys)), key=keys.__getitem__)
    return inverse(tuple(i + 1 for i in order))


def nearest_midpoints(pi, indices):
    """Allocate unused even heights nearest each pair's midpoint in J coordinates."""
    available = list(range(1, len(pi)))
    rho = [0] * len(available)
    for i in indices:
        midpoint = pi[i] + pi[i + 1] - 1
        r = min(available, key=lambda x: (abs(2 * x - midpoint), x))
        rho[i] = r
        available.remove(r)
    return tuple(rho)


def candidates(pi):
    m = len(pi)
    ascending = tuple(range(1, m))
    yield "sorted.ascending", ascending
    yield "sorted.descending", ascending[::-1]

    reductions = (
        ("drop_first", standardize(pi[1:])),
        ("drop_last", standardize(pi[:-1])),
        ("drop_min", tuple(x - 1 for x in pi if x != 1)),
        ("drop_max", tuple(x for x in pi if x != m)),
    )
    for label, reduced in reductions:
        for name, rho in transforms(reduced):
            yield label + "." + name, rho

    gaps = list(zip(pi, pi[1:]))
    by_key = (
        ("min_max", [(min(a, b), max(a, b)) for a, b in gaps]),
        ("max_min", [(max(a, b), min(a, b)) for a, b in gaps]),
        ("sum_min", [(a + b, min(a, b)) for a, b in gaps]),
        ("width_min", [(abs(b - a), min(a, b)) for a, b in gaps]),
        ("step_left", [(b - a, a) for a, b in gaps]),
    )
    for name, keys in by_key:
        ranked = gap_ranks(keys)
        yield "gap_rank." + name, ranked
        yield "gap_rank." + name + ".complement", complement(ranked)

    left_to_right = range(len(gaps))
    by_width = sorted(left_to_right, key=lambda i: abs(pi[i + 1] - pi[i]))
    for name, indices in (("left", left_to_right), ("right", reversed(left_to_right)),
                          ("narrow_first", by_width)):
        yield "midpoint." + name, nearest_midpoints(pi, indices)
