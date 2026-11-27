# Strict interleavings avoiding boxed 2143

Unrefereed, AI-assisted computational draft.

**GUESSED** (Conjecture 7.4). For every integer $m\ge1$ and every
$\pi\in S_m$, there exists $\rho\in S_{m-1}$ such that
$J_\rho(\pi)$ avoids $\operatorname{Box}(2143)$.
Here $J_{2i-1}=2\pi_i-1$ and $J_{2i}=2\rho_i$ at all valid
indices. A boxed 2143 consists of entries $a,b,c,d$ in positional
order with $b<a<d<c$ and no unselected entry between the outer
positions with value strictly between $b$ and $c$. For $m=1$ the even word
is empty. Sergey Kitaev, Dun Qiu and Chao Xu, *Coincidences and Growth
of Boxed Mesh Patterns*, arXiv:2609.13764v1, §7, p. 19, equation (21)
and Conjecture 7.4. [Paper](https://arxiv.org/html/2609.13764v1#S7) · [Exact source statement](../../targets/sergey-boxedmeshpatterns-7-4.md)

**COMPUTER-CHECKED** on 2026-11-27. The arXiv submission history listed only
v1. The OpenAlex record and its citing-works query both returned zero citing
works. Searches for the title, arXiv ID, strict interleaving, boxed 2143,
proof and counterexample found no solution. The OEIS query `"boxed 2143"`
and the Erdős Problems query `boxed mesh` returned no results. A GitHub
code search for `"boxed mesh"` in Formal Conjectures returned no matches.
[arXiv history](https://arxiv.org/abs/2609.13764) · [OpenAlex citing works](https://api.openalex.org/works?filter=cites:W7213333255) · [OEIS](https://oeis.org/search?q=%22boxed+2143%22) · [Erdős Problems](https://www.erdosproblems.com/search/boxed%20mesh) · [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) · [Earlier search log](../boxed-repro/README.md)

## All completions through size seven

**COMPUTER-CHECKED.** The file has one row per input. The minimum and maximum
in each row of the table below are counts of working even words for a single
input of that size. [Per-input counts and witness sets](counts.tsv)

| $m$ | Inputs | Pairs $(\pi,\rho)$ | Working pairs | Minimum | Maximum |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 2 | 2 | 2 | 1 | 1 |
| 3 | 6 | 12 | 10 | 1 | 2 |
| 4 | 24 | 144 | 90 | 2 | 6 |
| 5 | 120 | 2,880 | 1,169 | 5 | 24 |
| 6 | 720 | 86,400 | 20,609 | 10 | 109 |
| 7 | 5,040 | 3,628,800 | 468,620 | 23 | 545 |

**COMPUTER-CHECKED.** In `counts.tsv`, `count` is the number of set bits in
`witness_mask_hex`. Number the elements of $S_{m-1}$ in lexicographic order
starting at zero. Bit $r$ (bit zero is the least significant) records whether
the even word of rank $r$ works. For example, the row for $231$ has count
$1$ and mask $2$. Its only witness is $21$. The following decodes any row.

```python
from itertools import permutations

def witnesses(row):
    m = int(row["m"])
    mask = int(row["witness_mask_hex"], 16)
    for rank, rho in enumerate(permutations(range(1, m))):
        if (mask >> rank) & 1:
            yield rho
```

**PROVED** (pruning). Once a prefix contains a box, later positions lie to the
right of its rectangle and cannot block it. In a box-free prefix, a new box
has to end at the newly appended position. Checking after each individual
even and odd entry therefore discards only failing completions. With $k$
unused evens, each choice of the next even occupies a block of $(k-1)!$
consecutive ranks. This gives the bit offsets in the enumeration.

**COMPUTER-CHECKED.** The §7 verifier first reproduced $J_{21}(231)=34521$,
the recovery of $231$, the blocking entry $4$ in $24153$, and the reported
existence check through $m=8$. For the table, the prefix enumeration and a
second enumeration using the minimum and maximum of a possible box agreed
on every one of the 3,718,239 pair verdicts through $m=7$. Both predicates
come from the existing reproduction. [Enumeration and cross-check](counts.py) · [Reused predicates](../boxed-repro/finite_counts.py)

## Structure and counterexamples

**PROVED** (two symmetries). Write $W(\pi)$ for the set of working even
words, and let $T$ be inversion or reverse-complement. Then
$W(T\pi)=\{T\rho:\rho\in W(\pi)\}$. For inversion, transposing the
plot sends the odd points to the plot of the inverse odd permutation and the
even points to the plot of the inverse even permutation, in their respective
sublattices. For reverse-complement, a half turn sends each sublattice
to itself in reverse position and value order. Both transformations take
rectangles to rectangles, preserve emptiness, and fix the pattern $2143$.
Applying the same transformation a second time gives the reverse inclusion.

**COMPUTER-CHECKED.** Both symmetries held for the full saved sets through
$m=7$. The decreasing even word is the only fixed choice that works for
every input at $m=3$ and at $m=4$. Already at $m=5$, the witness sets for
$12354$ and $23415$ are disjoint. Thus any rule that works for every input
of size five must use information about the input.

## Direct construction tests

**COMPUTER-CHECKED.** Each of the following 75 formulas was tested on all
46,233 inputs of sizes one through eight. Each formula returns a single
even word using the input alone. The table of failures records all eight
failure counts per formula, the first failing input (by size, then
lexicographic order), its proposed even word and the four 1-based positions
of a boxed occurrence. [Failure counts and certificates](rules.tsv) · [Exact formulas](rules.py)

| Family | Number | Definition |
|---|---:|---|
| Sorted | 2 | Use the increasing or decreasing permutation of $[m-1]$. |
| Delete and transform | 60 | Delete the first position, last position, minimum value or maximum value. Replace remaining values by ranks. Apply one of 15 transforms to this reduced word. |
| Rank adjacent gaps | 10 | For each adjacent pair $(a,b)$ form one of the five keys below. Give each gap its 1-based rank among the keys, or the complement of that rank. |
| Assign nearest midpoints | 3 | Visit gaps from the left, from the right, or in increasing order of width $\lvert b-a\rvert$ (equal widths from the left). Assign the unused $r$ minimizing $\lvert 2r-(a+b-1)\rvert$, breaking ties by smaller $r$. |

**COMPUTER-CHECKED** (formula conventions). The 15 transforms are the eight
plot symmetries (optionally invert, then independently reverse and/or
complement), six fixed left cyclic shifts by $1,\ldots,6$, and a right cyclic
shift by one. Shifts are modulo word length, and the empty word maps to
itself. The five gap keys are $(\min(a,b),\max(a,b))$,
$(\max(a,b),\min(a,b))$, $(a+b,\min(a,b))$,
$(\lvert b-a\rvert,\min(a,b))$ and $(b-a,a)$, sorted lexicographically.

**COMPUTER-CHECKED.** All 75 have counterexamples. Of these rules, 69 first
fail at $m=3$, five at $m=4$, and one at $m=5$. The last is the decreasing
word. For $\pi=12354$ and $\rho=4321$, the interleaving is
$(1,8,3,6,5,4,9,2,7)$. Positions $(4,5,7,9)$ select $(6,5,9,7)$ and the
two unselected interior values $4,2$ are both below $5$. For that same input,
$\rho=1234$ works.

**COMPUTER-CHECKED.** Taking all the formulas together covers every input
through $m=6$. At $m=7$ they all fail on 18 inputs. The first is $2153674$,
which has 26 working even words, including $124563$. At $m=8$ they all fail
on 1,180 inputs, the first being $12548376$. Zero formulas qualified for
the conditional random tests at $m=9,10$.

## Reproduction and the size-nine search

From the repository root, run these commands to regenerate the two TSVs.
They use Python's standard library and integer arithmetic.

```sh
python3 -B drafts/boxed-rule/counts.py
python3 -B drafts/boxed-rule/test_rules.py
```

The separate size-nine script is ready for a manual run. It visits inputs
in lexicographic order and uses the existing prefix search to stop at the
first working even word for each input. It checks each witness using the
extrema predicate and writes one TSV row per input. An exhausted input
gets a `NO_WITNESS` row. Progress goes to standard error.
[Manual search script](search9.py)

```sh
python3 -B drafts/boxed-rule/search9.py > drafts/boxed-rule/search9.tsv
```

**COMPUTER-CHECKED** (scope). The size-nine script was syntax-checked only.
The exhaustive runs reported here stop at $m=7$ for full witness sets and
$m=8$ for the listed formulas. The general existence statement remains
**GUESSED** in this draft.
