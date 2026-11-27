"""Search m=9 in lexicographic order. Write TSV to stdout and progress to stderr."""

import csv
import sys
from math import factorial

from common import (
    boxed2143_by_extrema, digits, interleaving_witness, strict_interleaving,
    symmetric_group,
)


def main():
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    writer.writerow(("pi", "status", "first_rho"))
    missing = 0
    for searched, pi in enumerate(symmetric_group(9), 1):
        word = interleaving_witness(pi)
        if word is None:
            missing += 1
            writer.writerow((digits(pi), "NO_WITNESS", ""))
            print(f"Exhausted all completions for {pi=}", file=sys.stderr, flush=True)
        else:
            rho = tuple(x // 2 for x in word[1::2])
            if strict_interleaving(pi, rho) != word or boxed2143_by_extrema(word):
                raise ValueError(f"Invalid search witness for {pi=}, {rho=}")
            writer.writerow((digits(pi), "FOUND", digits(rho)))
        if searched % 10000 == 0:
            sys.stdout.flush()
            print(f"Searched {searched} inputs, {missing} without a witness",
                  file=sys.stderr, flush=True)
    if searched != factorial(9):
        raise ValueError(f"Incomplete search, visited {searched} inputs")
    print(f"Searched {searched} inputs, {missing} without a witness", file=sys.stderr)
    return int(missing != 0)


if __name__ == "__main__":
    sys.exit(main())
