"""Shared definitions from the boxed-repro draft and permutation operations."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "boxed-repro"))

from boxed import boxed_occurrences, standardize, strict_interleaving, symmetric_group
from finite_counts import boxed2143_by_extrema, ends_in_box2143, interleaving_witness


def inverse(word):
    positions = [0] * len(word)
    for i, x in enumerate(word, 1):
        positions[x - 1] = i
    return tuple(positions)


def reverse_complement(word):
    return tuple(len(word) + 1 - x for x in reversed(word))


def digits(word):
    """Compact encoding used only for single-digit permutations."""
    return "".join(map(str, word))
