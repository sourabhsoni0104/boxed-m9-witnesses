"""Check every direct construction on every input through m=8, then sample survivors."""

import csv
from collections import Counter
from math import factorial
from random import Random

from common import (
    HERE, boxed2143_by_extrema, boxed_occurrences, digits, ends_in_box2143,
    strict_interleaving, symmetric_group,
)
from rules import candidates


def read_masks():
    masks = {}
    with (HERE / "counts.tsv").open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            pi = tuple(map(int, row["pi"]))
            mask = int(row["witness_mask_hex"], 16)
            if pi in masks or len(pi) != int(row["m"]) or mask.bit_count() != int(row["count"]):
                raise ValueError(f"Invalid saved row {row}")
            masks[pi] = mask
    return masks


def avoids(word):
    return all(not ends_in_box2143(word[:end]) for end in range(4, len(word) + 1))


def check_rules():
    masks = read_masks()
    names = [name for name, _ in candidates((1,))]
    failures = {name: Counter() for name in names}
    first = {}
    for m in range(1, 9):
        ranks = {rho: i for i, rho in enumerate(symmetric_group(m - 1))}
        uncovered = 0
        first_uncovered = None
        for row, pi in enumerate(symmetric_group(m), 1):
            outcomes = {}
            mask = masks[pi] if m <= 7 else None
            for name, rho in candidates(pi):
                if rho not in outcomes:
                    word = strict_interleaving(pi, rho)
                    ok = avoids(word)
                    if mask is not None and ok != bool((mask >> ranks[rho]) & 1):
                        raise ValueError(f"Mask disagreement for {pi=}, {rho=}")
                    if m == 8 and row % 251 == 1 and ok == boxed2143_by_extrema(word):
                        raise ValueError(f"Extrema disagreement for {pi=}, {rho=}")
                    outcomes[rho] = ok
                if not outcomes[rho]:
                    failures[name][m] += 1
                    if name not in first:
                        word = strict_interleaving(pi, rho)
                        box = next(boxed_occurrences(word, (2, 1, 4, 3)))
                        first[name] = (digits(pi), digits(rho), ",".join(map(str, box)))
            if not any(outcomes.values()):
                uncovered += 1
                if first_uncovered is None:
                    first_uncovered = digits(pi)
        if row != factorial(m):
            raise ValueError(f"Incomplete size {m}")
        print(f"m={m} inputs={row} uncovered={uncovered} first_uncovered={first_uncovered}", flush=True)

    with (HERE / "rules.tsv").open("w", newline="") as output:
        writer = csv.writer(output, delimiter="\t", lineterminator="\n")
        writer.writerow(["rule", *(f"fail_m{m}" for m in range(1, 9)),
                         "first_pi", "first_rho", "box_positions_1_based"])
        for name in names:
            writer.writerow([name, *(failures[name][m] for m in range(1, 9)),
                             *first.get(name, ("", "", ""))])
    return [name for name in names if not failures[name]]


def sample_survivors(survivors):
    for m in (9, 10):
        seed = 260913764 + m
        rng = Random(seed)
        seen = set()
        failures = Counter()
        first = {}
        while len(seen) < 1000:
            pi = list(range(1, m + 1))
            rng.shuffle(pi)
            pi = tuple(pi)
            if pi in seen:
                continue
            seen.add(pi)
            for name, rho in candidates(pi):
                if name in survivors:
                    word = strict_interleaving(pi, rho)
                    hit = boxed2143_by_extrema(word)
                    if hit == avoids(word):
                        raise ValueError(f"Sampling disagreement for {pi=}, {rho=}")
                    if hit:
                        failures[name] += 1
                        first.setdefault(name, (pi, rho))
        for name in survivors:
            print(f"{name} m={m} seed={seed} tested={len(seen)} failures={failures[name]} "
                  f"first={first.get(name)}")


if __name__ == "__main__":
    survivors = check_rules()
    print("Surviving rules:", survivors, flush=True)
    if survivors:
        sample_survivors(survivors)
