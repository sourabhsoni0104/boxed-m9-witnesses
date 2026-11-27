# Witnesses for Conjecture 7.4 of arXiv:2609.13764, m = 9

Conjecture 7.4 of "Coincidences and Growth of Boxed Mesh Patterns" (Kitaev, Qiu, Xu, arXiv:2609.13764v1): for every pi in S_m there is a rho in S_(m-1) such that the strict interleaving J_rho(pi) = (2pi_1 - 1, 2rho_1, 2pi_2 - 1, ..., 2rho_(m-1), 2pi_m - 1) avoids Box(2143). The paper reports verification for m <= 8.

## Result

For m = 9, every one of the 362,880 permutations pi has a rho in S_8 for which J_rho(pi) avoids Box(2143). `search9_results.tsv.gz` lists one working rho for each pi (columns: pi, status, first_rho).

This does not prove the conjecture for general m. It is not peer reviewed. The code was written with AI assistance (GPT-6.2 Astra in OpenAI Codex).

## Check it yourself (about 30 seconds)

    gzip -dc search9_results.tsv.gz | python3 code/independent.py full

`independent.py` uses only the Python standard library. It was written from the paper's definitions: Eq. 21 for J_rho(pi), and the direct bounding-rectangle definition of a boxed occurrence, not Theorem 3.2. It reproduces the paper's counts of Box(2143)-avoiders (23 at n = 4, 106 at n = 5) and the example J_21(231) = 34521.

## Files

- `search9_results.tsv.gz`: one row per pi in S_9.
- `code/independent.py`: the separately written checker.
- `code/search9.py`, `code/common.py`: the search that produced the table.
