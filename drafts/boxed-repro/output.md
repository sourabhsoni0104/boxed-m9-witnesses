# Reproduction output

**COMPUTER-CHECKED** comparisons with arXiv:2609.13764v1.

The middle column includes values implied by the printed examples. In §7 the expected number of inputs at each size is m! from the authors' statement that every input through m=8 has a witness.

| Example | Paper value or implication | Python |
|---|---|---|
| §1 classical 132 in 24513 | ['243', '253'] | ['243', '253'] |
| §2 mesh 2413 plot | ((1, 2), (2, 4), (3, 1), (4, 3)) | ((1, 2), (2, 4), (3, 1), (4, 3)) |
| §2 displayed mesh in its own host, positions | [(1, 2, 3, 4)] | [(1, 2, 3, 4)] |
| §2 boxed 123 shaded cells | [(1, 1), (1, 2), (2, 1), (2, 2)] | [(1, 1), (1, 2), (2, 1), (2, 2)] |
| Fig. 1 enclosed diagonals of boxed 132 | [] | [] |
| Fig. 1 boxed 2413 pointless square | [((2, 2),)] | [((2, 2),)] |
| Fig. 1 boxed 123 highlighted SE diagonal | True | True |
| §2 listed boxed meshes without an enclosed diagonal, lengths 1–4 | ['1', '12', '21', '132', '213', '231', '312'] | ['1', '12', '21', '132', '213', '231', '312'] |
| §4 orbit of boxed 2143 | ['2143', '3412'] | ['2143', '3412'] |
| §4 orbit of boxed 2413 | ['2413', '3142'] | ['2413', '3142'] |
| §§1,4 boxed 2143 avoiders, n=0 | 1 | 1 |
| §§1,4 boxed 2143 avoiders, n=1 | 1 | 1 |
| §§1,4 boxed 2143 avoiders, n=2 | 2 | 2 |
| §§1,4 boxed 2143 avoiders, n=3 | 6 | 6 |
| §§1,4 boxed 2143 avoiders, n=4 | 23 | 23 |
| §§1,4 boxed 2143 avoiders, n=5 | 106 | 106 |
| §§1,4 boxed 2413 avoiders, n=0 | 1 | 1 |
| §§1,4 boxed 2413 avoiders, n=1 | 1 | 1 |
| §§1,4 boxed 2413 avoiders, n=2 | 2 | 2 |
| §§1,4 boxed 2413 avoiders, n=3 | 6 | 6 |
| §§1,4 boxed 2413 avoiders, n=4 | 23 | 23 |
| §§1,4 boxed 2413 avoiders, n=5 | 104 | 104 |
| §§1,4 boxed 3412 avoiders, n=0 | 1 | 1 |
| §§1,4 boxed 3412 avoiders, n=1 | 1 | 1 |
| §§1,4 boxed 3412 avoiders, n=2 | 2 | 2 |
| §§1,4 boxed 3412 avoiders, n=3 | 6 | 6 |
| §§1,4 boxed 3412 avoiders, n=4 | 23 | 23 |
| §§1,4 boxed 3412 avoiders, n=5 | 106 | 106 |
| §§1,4 boxed 3142 avoiders, n=0 | 1 | 1 |
| §§1,4 boxed 3142 avoiders, n=1 | 1 | 1 |
| §§1,4 boxed 3142 avoiders, n=2 | 2 | 2 |
| §§1,4 boxed 3142 avoiders, n=3 | 6 | 6 |
| §§1,4 boxed 3142 avoiders, n=4 | 23 | 23 |
| §§1,4 boxed 3142 avoiders, n=5 | 104 | 104 |
| §5 boxed 1432, printed pointless cell outside bond 1 | (2, 1) | (2, 1) |
| §5 boxed 4123, printed pointless cell outside bond 1 | (2, 3) | (2, 3) |
| §5 boxed 2143, printed pointless cell outside bond 2 | (1, 3) | (1, 3) |
| §5 boxed 3412, printed pointless cell outside bond 2 | (1, 1) | (1, 1) |
| §5 boxed 2341, printed pointless cell outside bond 3 | (2, 1) | (2, 1) |
| §5 boxed 3214, printed pointless cell outside bond 3 | (2, 3) | (2, 3) |
| 15324, printed bonded witness 1534 | 1534 | 1534 |
| 15324, 1423 candidates and blocking values | [('1534', '2'), ('1524', '3')] | [('1534', '2'), ('1524', '3')] |
| 15324, boxed 1423 occurrences | 0 | 0 |
| 24315, printed bonded witness 2415 | 2415 | 2415 |
| 24315, 2314 candidates and blocking values | [('2415', '3'), ('2315', '4')] | [('2415', '3'), ('2315', '4')] |
| 24315, boxed 2314 occurrences | 0 | 0 |
| 42351, printed bonded witness 4251 | 4251 | 4251 |
| 42351, 3241 candidates and blocking values | [('4251', '3'), ('4351', '2')] | [('4251', '3'), ('4351', '2')] |
| 42351, boxed 3241 occurrences | 0 | 0 |
| 51342, printed bonded witness 5132 | 5132 | 5132 |
| 51342, 4132 candidates and blocking values | [('5132', '4'), ('5142', '3')] | [('5132', '4'), ('5142', '3')] |
| 51342, boxed 4132 occurrences | 0 | 0 |
| Fig. 2 boxed 2413 cells | [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3)] | [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3)] |
| Fig. 2 vincular column | [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)] | [(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)] |
| Fig. 2 bivincular row and column | [(0, 2), (1, 2), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 2), (4, 2)] | [(0, 2), (1, 2), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 2), (4, 2)] |
| §5 boundary SE diagonal in the bivincular 15342 mesh | True | True |
| §5 same diagonal in boxed 15342 | False | False |
| §6 boxed 123 avoiders, n=0 | 1 | 1 |
| §6 boxed 123 by direct rectangles, n=0 | 1 | 1 |
| §6 boxed 123 avoiders, n=1 | 1 | 1 |
| §6 boxed 123 by direct rectangles, n=1 | 1 | 1 |
| §6 boxed 123 avoiders, n=2 | 2 | 2 |
| §6 boxed 123 by direct rectangles, n=2 | 2 | 2 |
| §6 boxed 123 avoiders, n=3 | 5 | 5 |
| §6 boxed 123 by direct rectangles, n=3 | 5 | 5 |
| §6 boxed 123 avoiders, n=4 | 15 | 15 |
| §6 boxed 123 by direct rectangles, n=4 | 15 | 15 |
| §6 boxed 123 avoiders, n=5 | 51 | 51 |
| §6 boxed 123 by direct rectangles, n=5 | 51 | 51 |
| §6 boxed 123 avoiders, n=6 | 194 | 194 |
| §6 boxed 123 by direct rectangles, n=6 | 194 | 194 |
| §6 boxed 123 avoiders, n=7 | 810 | 810 |
| §6 boxed 123 by direct rectangles, n=7 | 810 | 810 |
| §6 boxed 123 avoiders, n=8 | 3675 | 3675 |
| §6 boxed 123 avoiders, n=9 | 17935 | 17935 |
| §6 boxed 123 avoiders, n=10 | 93481 | 93481 |
| §6 boxed 123 avoiders, n=11 | 517129 | 517129 |
| §6 boxed 123 avoiders, n=12 | 3021133 | 3021133 |
| §6 boxed 123 avoiders, n=13 | 18559966 | 18559966 |
| §6 boxed 123 avoiders, n=14 | 119468349 | 119468349 |
| §6 boxed 123 avoiders, n=15 | 803213656 | 803213656 |
| §6 boxed 123 avoiders, n=16 | 5624984106 | 5624984106 |
| §6 boxed 123 avoiders, n=17 | 40932781511 | 40932781511 |
| 24153, printed bonded witness 2153 | 2153 | 2153 |
| 24153, 2143 candidates and blocking values | [('2153', '4')] | [('2153', '4')] |
| 24153, boxed 2143 occurrences | 0 | 0 |
| Eq. 21, m=1 and empty even word | (1,) | (1,) |
| Eq. 21, J_21(231) | (3, 4, 5, 2, 1) | (3, 4, 5, 2, 1) |
| §7 boxed 2143 occurrences in J_21(231) | 0 | 0 |
| Eq. 22, odd-position entries | (3, 5, 1) | (3, 5, 1) |
| Eq. 22, recovered input | (2, 3, 1) | (2, 3, 1) |
| §7 inputs with a verified witness, m=1 | 1 | 1 |
| §7 inputs with a verified witness, m=2 | 2 | 2 |
| §7 inputs with a verified witness, m=3 | 6 | 6 |
| §7 inputs with a verified witness, m=4 | 24 | 24 |
| §7 inputs with a verified witness, m=5 | 120 | 120 |
| §7 inputs with a verified witness, m=6 | 720 | 720 |
| §7 inputs with a verified witness, m=7 | 5040 | 5040 |
| §7 inputs with a verified witness, m=8 | 40320 | 40320 |
| §8 boxed 12 shaded cells | [(1, 1)] | [(1, 1)] |
| §8 D_0 unimodal | True | True |
| §8 D_1 unimodal | True | True |
| §8 D_2 unimodal | True | True |
| §8 D_3 coefficients, ascending degree | [1, 2, 3] | [1, 2, 3] |
| §8 D_3 unimodal | True | True |
| §8 D_4 unimodal | True | True |
| §8 D_5 unimodal | True | True |
| §8 D_6 unimodal | True | True |
| §8 D_7 coefficients of degrees 10,11,12 | [129, 26, 7] | [129, 26, 7] |
| §8 D_7 log-concavity inequality | True | True |
| §8 D_7 unimodal | True | True |
| §8 D_8 unimodal | True | True |
| §8 D_9 unimodal | True | True |
| §8 D_10 unimodal | True | True |
| §8 D_11 unimodal | True | True |

**COMPUTER-CHECKED** Theorem 3.2. The columns count hosts and distinct boxed occurrences.

| n | hosts | occurrences |
|---|---:|---:|
| 0 | 1 | 0 |
| 1 | 1 | 1 |
| 2 | 2 | 6 |
| 3 | 6 | 40 |
| 4 | 24 | 308 |
| 5 | 120 | 2700 |
| 6 | 720 | 26520 |
| 7 | 5040 | 288120 |
