"""Enumerate every working even word through m=7 and save its lexicographic rank."""

import csv
from math import factorial

from common import (
    HERE, boxed2143_by_extrema, digits, ends_in_box2143, inverse,
    reverse_complement, strict_interleaving, symmetric_group,
)


def witness_mask(pi):
    """Bit r is set precisely when the permutation of zero-based rank r works."""
    odds = tuple(2 * x - 1 for x in pi)

    def visit(prefix, available, gap):
        if not available:
            return 1
        block_size = factorial(len(available) - 1)
        mask = 0
        for j, even in enumerate(available):
            with_even = prefix + (even,)
            with_odd = with_even + (odds[gap],)
            if ends_in_box2143(with_even) or ends_in_box2143(with_odd):
                continue
            rest = available[:j] + available[j + 1:]
            mask |= visit(with_odd, rest, gap + 1) << (j * block_size)
        return mask

    return visit(odds[:1], tuple(range(2, 2 * len(pi), 2)), 1)


def check_masks(m, masks):
    rhos = list(symmetric_group(m - 1))
    # Transposition and a half turn preserve boxed 2143. Check all pairs.
    ranks = {rho: i for i, rho in enumerate(rhos)}
    for transform in (inverse, reverse_complement):
        target_bits = [1 << ranks[transform(rho)] for rho in rhos]
        for pi, mask in masks.items():
            transformed = sum(bit for i, bit in enumerate(target_bits) if (mask >> i) & 1)
            if transformed != masks[transform(pi)]:
                raise ValueError(f"Symmetry mismatch for {transform.__name__}, {pi=}")

    # Decide every individual pair again from its extrema, without any pruning.
    for pi, mask in masks.items():
        direct = sum(1 << i for i, rho in enumerate(rhos)
                     if not boxed2143_by_extrema(strict_interleaving(pi, rho)))
        if direct != mask:
            raise ValueError(f"Extrema mismatch for {pi=}, differing bits={direct ^ mask:x}")


def main():
    path = HERE / "counts.tsv"
    with path.with_suffix(".tmp").open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(("m", "pi", "count", "witness_mask_hex"))
        for m in range(1, 8):
            masks = {pi: witness_mask(pi) for pi in symmetric_group(m)}
            check_masks(m, masks)
            counts = [mask.bit_count() for mask in masks.values()]
            for (pi, mask), count in zip(masks.items(), counts):
                writer.writerow((m, digits(pi), count, format(mask, "x")))
            print(f"m={m} inputs={len(masks)} witnesses={sum(counts)} "
                  f"min={min(counts)} max={max(counts)}", flush=True)
    path.with_suffix(".tmp").replace(path)


if __name__ == "__main__":
    main()
