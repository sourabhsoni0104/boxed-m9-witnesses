# Conjecture 7.4 (arXiv:2609.13764v1), witness search for m = 9

**Claim.** For every permutation π of size 9, a permutation ρ of size 8 exists such that the strict interleaving J_ρ(π) avoids boxed 2143. The authors verified m ≤ 8.

**How it was checked.** Exhaustive search over all 362,880 inputs (drafts/boxed-rule/search9.py), then re-checked by an independently written program (drafts/boxed-verify/independent.py) that agreed with the paper's counts (23 and 106 avoiders of boxed 2143 at n = 4, 5) and caught planted errors.

**Status.** Unrefereed, AI-assisted (GPT-6.2 Astra in Codex). Novelty check on 27/11/26 found no prior m ≥ 9 result. This does not prove the conjecture for general m.

**Reproduce.**
    python3 drafts/boxed-verify/independent.py full < search9_results.tsv
(search9_results.tsv.gz is in drafts/boxed-rule/.)
