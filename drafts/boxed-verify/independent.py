"""Draft, unrefereed, AI-assisted. Verify m = 9 witnesses supplied on stdin.

GUESSED (Conjecture 7.4). For every m >= 1 and every pi in S_m there
exists rho in S_(m-1) such that J_rho(pi) avoids boxed 2143.
Source: Kitaev, Qiu and Xu, Coincidences and Growth of Boxed Mesh Patterns,
arXiv:2609.13764v1, Eq. (21) and Definition 3.1 in boxed_patterns_final.tex.

Prior-solution search (2026-11-27): checked the arXiv version history (v1)
and searched by title, paper ID and statement for citing papers and in OEIS
and formal-conjectures. Also consulted the repository's citation and catalogue
audit in targets/candidates.md for OpenAlex and the Erdős Problems search.
These checks turned up no resolution of Conjecture 7.4.

Usage: independent.py {self-test,controls,sample,full}
Both controls and sample consume the header and the first 1,000 data rows.
The full mode reads through EOF and requires all 9! distinct inputs.
"""

import argparse
from itertools import combinations, islice, permutations
from math import factorial
from random import Random
import sys
from time import perf_counter_ns


SAMPLE_ROWS = 1_000


def interleave(pi, rho):
    """Eq. (21), for pi and rho of sizes m and m-1."""
    word = [0] * (2 * len(pi) - 1)
    word[::2] = [2 * value - 1 for value in pi]
    word[1::2] = [2 * value for value in rho]
    return word


def boxed_2143(word):
    """Return four zero-based positions of a boxed occurrence, or None."""
    for i, j, k, last in combinations(range(len(word)), 4):
        if word[j] < word[i] < word[last] < word[k]:
            # i and last are on the vertical sides, j and k on the horizontal
            # sides. Any point in the open rectangle is therefore unselected.
            for pos in range(i + 1, last):
                if word[j] < word[pos] < word[k]:
                    break
            else:
                return i, j, k, last
    return None


def self_test():
    example = interleave((2, 3, 1), (2, 1))
    if example != [3, 4, 5, 2, 1] or boxed_2143(example) is not None:
        raise ValueError(f"paper example failed for J_21(231) = {example}")

    planted = [
        ((2, 1, 4, 3), (0, 1, 2, 3)),
        ((1, 4, 3, 6, 5, 2), (1, 2, 3, 4)),
        ((3, 2, 1, 5, 6, 4), (0, 1, 3, 5)),  # gaps below and above the box
    ]
    for word, expected in planted:
        found = boxed_2143(word)
        if found != expected:
            raise ValueError(f"planted occurrence in {word}: expected {expected}, got {found}")

    # 2,1,5,4 is the only classical 2143 here. The middle 3 blocks it.
    if boxed_2143((2, 1, 3, 5, 4)) is not None:
        raise ValueError("mistook a blocked classical 2143 for a boxed occurrence")

    for size, expected in ((4, 23), (5, 106)):
        words = permutations(range(1, size + 1))
        avoiders = sum(boxed_2143(word) is None for word in words)
        if avoiders != expected:
            raise ValueError(f"S_{size}: counted {avoiders} avoiders, expected {expected}")
        print(f"COMPUTER-CHECKED: {avoiders} of {factorial(size)} permutations in S_{size} avoid boxed 2143.")


def permutation(token, digits, name, line_number):
    if "".join(sorted(token)) != digits:
        raise ValueError(f"line {line_number}: invalid {name} in S_{len(digits)}: {token!r}")
    return tuple(map(int, token))


def read_witnesses(stream, sample):
    header = stream.readline().rstrip("\r\n")
    if header != "pi\tstatus\tfirst_rho":
        raise ValueError(f"unexpected TSV header: {header!r}")

    rows = islice(stream, SAMPLE_ROWS) if sample else stream
    seen = set()
    for line_number, line in enumerate(rows, start=2):
        fields = line.rstrip("\r\n").split("\t")
        if len(fields) != 3:
            raise ValueError(f"line {line_number}: expected 3 TSV fields, got {len(fields)}")
        pi_text, status, rho_text = fields
        if status != "FOUND":
            raise ValueError(f"line {line_number}: pi={pi_text!r} has status {status!r}")
        pi = permutation(pi_text, "123456789", "pi", line_number)
        rho = permutation(rho_text, "12345678", "rho", line_number)
        if pi_text in seen:
            raise ValueError(f"line {line_number}: duplicate pi={pi_text}")
        seen.add(pi_text)
        yield pi, rho

    # PROVED: seen is a subset of S_9. If it has 9! elements, it equals S_9.
    expected = SAMPLE_ROWS if sample else factorial(9)
    if len(seen) != expected:
        raise ValueError(f"expected {expected:,} distinct pi, found {len(seen):,}")


def verify(stream, sample):
    count = 0
    for count, (pi, rho) in enumerate(read_witnesses(stream, sample), start=1):
        word = interleave(pi, rho)
        witness = boxed_2143(word)
        if witness is not None:
            positions = tuple(p + 1 for p in witness)
            values = tuple(word[p] for p in witness)
            pi_text = "".join(map(str, pi))
            rho_text = "".join(map(str, rho))
            raise ValueError(
                f"line {count + 1}: pi={pi_text}, rho={rho_text}, J={word}, "
                f"boxed 2143 at one-based positions {positions} with values {values}"
            )
    return count


def naive_occurrences(word):
    """Enumerate every boxed 2143 by standardization and a closed rectangle count."""
    points = list(enumerate(word))
    occurrences = []
    for chosen in combinations(points, 4):
        xs, ys = zip(*chosen)
        ordered = sorted(ys)
        ranks = tuple(ordered.index(y) + 1 for y in ys)
        if ranks != (2, 1, 4, 3):
            continue
        left, right = min(xs), max(xs)
        bottom, top = min(ys), max(ys)
        inside = sum(left <= x <= right and bottom <= y <= top for x, y in points)
        if inside == 4:
            occurrences.append(xs)
    return occurrences


def random_permutation(rng, size):
    entries = list(range(1, size + 1))
    rng.shuffle(entries)
    return entries


def run_controls(stream):
    word_rng = Random(2143)
    flagged = sum(
        boxed_2143(random_permutation(word_rng, 17)) is not None
        for _ in range(10_000)
    )
    print(f"COMPUTER-CHECKED: {flagged:,}/10,000 random words flagged (seed 2143).")

    rho_rng = Random(2144)
    corrupted_flags = 0
    changed = 0
    for pi, original_rho in read_witnesses(stream, sample=True):
        if boxed_2143(interleave(pi, original_rho)) is not None:
            raise ValueError(f"original witness fails before corruption: pi={pi}, rho={original_rho}")
        replacement = random_permutation(rho_rng, 8)
        changed += tuple(replacement) != original_rho
        corrupted_flags += boxed_2143(interleave(pi, replacement)) is not None
    print(f"COMPUTER-CHECKED: 0/{SAMPLE_ROWS:,} originals flagged, "
          f"{corrupted_flags:,}/{SAMPLE_ROWS:,} random replacements flagged "
          f"({changed:,} changed, seed 2144).")

    check_rng = Random(2145)
    containing = 0
    for trial in range(1, 501):
        word = random_permutation(check_rng, 17)
        witness = boxed_2143(word)
        occurrences = naive_occurrences(word)
        if (witness is None and occurrences) or (witness is not None and witness not in occurrences):
            raise ValueError(f"cross-check trial {trial}: word={word}, "
                             f"fast witness={witness}, naive occurrences={occurrences}")
        containing += bool(occurrences)
    print(f"COMPUTER-CHECKED: agreement on 500/500 random words "
          f"({containing} containing, {500 - containing} avoiding, seed 2145).")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("mode", choices=("self-test", "controls", "sample", "full"))
    args = parser.parse_args()
    self_test()
    print("COMPUTER-CHECKED: paper example, three planted occurrences and one blocked occurrence.")
    if args.mode == "self-test":
        return
    if args.mode == "controls":
        run_controls(sys.stdin)
        return

    start = perf_counter_ns()
    count = verify(sys.stdin, sample=args.mode == "sample")
    elapsed_ns = perf_counter_ns() - start
    scope = "first 1,000 rows" if args.mode == "sample" else "all of S_9"
    print(f"COMPUTER-CHECKED ({scope}): {count:,} distinct pi with valid avoiding witnesses.")
    print(f"Verification elapsed: {elapsed_ns:,} ns")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        sys.exit(f"FAIL: {error}")
