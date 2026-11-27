# Reproducing Conjecture 7.4's definitions and examples

Unrefereed, AI-assisted draft.

**GUESSED** (Conjecture 7.4). “Let $m\geq 1$. For every $\pi\in\mathfrak S_m$, there exists $\rho\in\mathfrak S_{m-1}$ such that $J_\rho(\pi)$ avoids $\operatorname{Box}(2143)$.”

Sergey Kitaev, Dun Qiu and Chao Xu, *Coincidences and Growth of Boxed Mesh Patterns*, arXiv:2609.13764v1, §7, p. 19. [Versioned paper](https://arxiv.org/abs/2609.13764v1) · [Local TeX](../../sources/2609.13764/boxed_patterns_final.tex#L1532)

## Prior-solution search

**COMPUTER-CHECKED** on 2026-11-27. The following searches returned no solution to the quantified interleaving statement.

| Source | Search or observation |
|---|---|
| [arXiv submission history](https://arxiv.org/abs/2609.13764) | The only listed submission was v1, 12 September 2026. |
| [OpenAlex](https://openalex.org/W7213333255) | The DOI record gave `cited_by_count = 0`. A separate Semantic Scholar API request was rate-limited. |
| Literature search | Queried the exact paper title and arXiv ID, and combinations of “strict interleaving”, “boxed”, “2143”, “proof”, “solution” and “counterexample”. |
| [OEIS](https://oeis.org/A117106/internal) | Searched for boxed 2143, interleavings and the avoidance prefix 1,2,6,23,106. A117106 is the related semi-Baxter enumeration. |
| [Erdős Problems](https://www.erdosproblems.com/search/boxed%20mesh) | The catalogue search for “boxed mesh” returned “No results found.” |
| [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) | Repository and site searches for “strict interleaving”, “boxed mesh”, and the arXiv ID returned no matching formalization. |

## Definitions

The numbering and positions below follow the paper. The program reports positions starting at 1.

1. **Alphabet and permutation** (§1, lines 116–118). $[n]=\{1,\ldots,n\}$. A word in $S_n$ uses each member of $[n]$ exactly once. $S_0$ contains the single empty word $\varepsilon$. The plot of $\pi$ consists of the points $(i,\pi_i)$.
2. **Classical pattern, standardization and occurrence** (§§1–2, lines 118–124, 333–337). A length-$k$ classical pattern is a permutation $\tau\in S_k$. To standardize a distinct-letter word, replace each letter by its rank, smallest first. Increasing indices $i_1<\cdots<i_k$ select an occurrence if the selected word standardizes to $\tau$. Equivalently, every pair has the same relative order in both words.
3. **Mesh pattern and occurrence** (§2, lines 339–357). A mesh is a pair $(\tau,R)$, where $R\subseteq\{0,\ldots,k\}^2$ specifies shaded unit cells by their lower left corners. Sort the selected values as $v_1<\cdots<v_k$, and append the boundary coordinates $i_0=v_0=0$, $i_{k+1}=v_{k+1}=n+1$. A classical occurrence survives the shading if every $(a,b)\in R$ has no plot point $(j,\pi_j)$ with $i_a<j<i_{a+1}$ and $v_b<\pi_j<v_{b+1}$. Empty shading gives classical occurrences.
4. **Boxed pattern and occurrence** (§2, lines 359–365 and Definition 3.1). $\mathrm B(\tau)=\operatorname{Box}(\tau)$ shades all cells in $\{1,\ldots,k-1\}^2$. Equivalently, the open rectangle between the outermost selected positions and values contains no *unselected* point. For $2143$, selected values $a,b,c,d$ in positional order must satisfy $b<a<d<c$. Any unselected point between the first and last positions with value strictly between $b$ and $c$ blocks that candidate.
5. **Containment and avoidance** (§1, lines 126–128). A permutation contains a specified pattern if at least one occurrence exists. It avoids the pattern if the occurrence count is zero. $\mathrm{Av}_n(P)$ is the set of such avoiders in $S_n$.
6. **Strict interleaving** (§7, equation 21). For $m\ge1$, $\pi\in S_m$ and $\rho\in S_{m-1}$, the word $J_\rho(\pi)\in S_{2m-1}$ has $J_{2i-1}=2\pi_i-1$ for $1\le i\le m$ and $J_{2i}=2\rho_i$ for $1\le i<m$. Exactly one even value fills each internal gap. When $m=1$, $\rho=\varepsilon$. Equation 22 recovers $\pi_i=(J_{2i-1}+1)/2$.

**PROVED** in the cited paper (Theorem 3.2). For an integer interval $I=[u,v]$, the restriction $\pi|_I$ keeps entries with values in $I$ in their original order. A consecutive factor consists of adjacent entries of the restricted word. A permutation contains $\operatorname{Box}(\tau)$ if and only if some such factor standardizes to $\tau$. Its entries can be separated in the original word.

## Reproduction

From the repository root, run `python3 -B drafts/boxed-repro/verify.py`. The verifier uses Python's standard library and integer arithmetic. A mismatch prints its input and both values and terminates the run. [Definitions](boxed.py) · [Finite enumerations](finite_counts.py) · [Verifier](verify.py) · [Side-by-side output](output.md)

The comparisons follow the published v1 text. The longer boxed $2143$ count table at TeX lines 1479–1497 is commented out in the source. The output identifies expectations derived from a printed example, including $m!$ for the reported strict-interleaving check.

- **COMPUTER-CHECKED, §§1–5.** Reproduced the occurrence and shading examples, both exceptional symmetry orbits, the avoidance table, and the explicit cells, candidates and blockers in the coincidence examples.
- **COMPUTER-CHECKED, §6.** Counted boxed $123$ avoiders through $n=17$ by recording which earlier entries could start a box ending at each unused value. Direct enumeration of rectangles through $n=7$ gives the same counts. In particular, $194$ of the $720$ length-six permutations avoid boxed $123$, as v1 reports.
- **COMPUTER-CHECKED, §7.** In $24153$, the unique classical $2143$ is $2153$, and the entry $4$ blocks it. The example $J_{21}(231)=34521$ has zero boxed $2143$ occurrences and recovers $231$. For each input through the authors' bound $m=8$, the search stops at its first witness. A separate test checks its strict form and checks avoidance by considering every possible pair of lowest and highest selected entries.
- **COMPUTER-CHECKED, §8.** Recomputed the printed boxed $12$ distribution coefficients and unimodality through $n=11$ by maximum insertion. For $n\le7$, direct rectangle counts independently check every coefficient.
- **COMPUTER-CHECKED, Theorem 3.2.** For each of the 5,914 permutations of sizes 0–7, the verifier compares the sets of (original positions, standardized pattern) obtained from Definition 3.1 and from **all** consecutive factors of **all** value intervals. Set comparison checks absent patterns as well as present ones and counts each occurrence once even when several intervals witness it. It covers every nonempty length $1\le k\le n$ simultaneously. Longer patterns have no candidate positions on either side. The empty host is included. Mesh shading gives the same verdict for each individual selection.
