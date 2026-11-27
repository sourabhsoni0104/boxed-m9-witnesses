# Conjecture 7.4 of arXiv:2609.13764 holds for m = 9

A computational check of Conjecture 7.4 from *Coincidences and Growth of Boxed Mesh Patterns* (Kitaev, Qiu, Xu, [arXiv:2609.13764](https://arxiv.org/abs/2609.13764)). The paper verifies the conjecture for m ≤ 8. This repository covers m = 9.

## Statement

For every π ∈ S_m there is a ρ ∈ S_(m−1) such that

J_ρ(π) = (2π₁ − 1, 2ρ₁, 2π₂ − 1, …, 2ρ_(m−1), 2π_m − 1)

avoids the boxed mesh pattern Box(2143).

## Result

Every one of the 362,880 permutations in S_9 has such a ρ ∈ S_8. One witness per π is listed in `search9_results.tsv.gz`, with columns `pi`, `status` and `first_rho`.

## Check it (about 30 seconds, Python standard library only)

```bash
gzip -dc search9_results.tsv.gz | python3 code/independent.py full
```

The checker was written separately from the search, directly from the paper's definitions (Eq. 21 and the bounding-rectangle definition of a boxed occurrence, not Theorem 3.2). It reproduces the paper's avoider counts (23 at n = 4, 106 at n = 5) and the example J_21(231) = 34521.

## Files

- `search9_results.tsv.gz`: witness table
- `code/independent.py`: independent checker
- `code/search9.py`, `code/common.py`: search code

## Limitations

Covers m = 9 only and is not a proof for general m. Not peer reviewed. Code written with AI assistance (GPT-6.2 Astra in OpenAI Codex).
