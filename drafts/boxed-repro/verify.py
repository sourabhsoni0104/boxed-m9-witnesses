"""Run from any directory. Each comparison stops the process on its first mismatch."""

from itertools import combinations
from math import factorial

from boxed import (
    avoids_box, blockers, boxed_cells, boxed_occurrences, boxed_selections,
    classical_occurrences, interval_factors, mesh_occurrences, plot, recover_input,
    respects_shading, standardize, strict_interleaving, symmetric_group, values,
)
from finite_counts import (
    box12_distributions, box123_count, boxed2143_by_extrema,
    count_box123_completions, ends_in_box2143, interleaving_witness,
)


def compare(label, expected, computed, show=True):
    if expected != computed:
        raise SystemExit(f"MISMATCH | {label} | expected {expected} | computed {computed}")
    if show:
        print(f"| {label} | {expected} | {computed} |", flush=True)


def perm(digits):
    return tuple(map(int, digits))


def compact(word):
    return "".join(map(str, word))


def enclosed_diagonals(pattern, cells=None):
    """§2 closed vertices, for the marked cells in Figure 1 and the §5 table."""
    if cells is None:
        cells = boxed_cells(pattern)
    points = set(plot(pattern))
    found = set()
    for a, b in cells:
        corners = {(a + i, b + j) for i in (0, 1) for j in (0, 1)}
        if points.isdisjoint(corners):
            found.add(((a, b),))
        for step in (-1, 1):
            line = [(a, b)]
            x, y = a + 1, b + step
            while (x, y) in cells:
                line.append((x, y))
                start_height = b + (step == -1)
                vertices = [(a + t, start_height + t * step) for t in range(len(line) + 1)]
                if points.intersection(vertices) == set(vertices[1:-1]):
                    found.add(tuple(line))
                x, y = x + 1, y + step
    return found


def certificate(host, pattern, bond, witness, expected):
    word, tau = perm(host), perm(pattern)
    column = {(bond, y) for y in range(len(tau) + 1)}
    bonded = {compact(values(word, p)) for p in mesh_occurrences(word, tau, column)}
    compare(f"{host}, printed bonded witness {witness}", witness,
            witness if witness in bonded else sorted(bonded))
    candidates = [(compact(values(word, p)), compact(values(word, blockers(word, p))))
                  for p in classical_occurrences(word, tau)]
    compare(f"{host}, {pattern} candidates and blocking values", expected, candidates)
    compare(f"{host}, boxed {pattern} occurrences", 0, len(list(boxed_occurrences(word, tau))))


def diagrams_and_certificates():
    w = perm("24513")
    compare("§1 classical 132 in 24513", ["243", "253"],
            [compact(values(w, p)) for p in classical_occurrences(w, perm("132"))])
    tau = perm("2413")
    compare("§2 mesh 2413 plot", ((1, 2), (2, 4), (3, 1), (4, 3)), plot(tau))
    compare("§2 displayed mesh in its own host, positions", [(1, 2, 3, 4)],
            list(mesh_occurrences(tau, tau, {(0, 1), (2, 2), (3, 0)})))
    compare("§2 boxed 123 shaded cells", [(1, 1), (1, 2), (2, 1), (2, 2)],
            sorted(boxed_cells(perm("123"))))
    compare("Fig. 1 enclosed diagonals of boxed 132", [], sorted(enclosed_diagonals(perm("132"))))
    compare("Fig. 1 boxed 2413 pointless square", [((2, 2),)], sorted(enclosed_diagonals(tau)))
    compare("Fig. 1 boxed 123 highlighted SE diagonal", True,
            ((1, 2), (2, 1)) in enclosed_diagonals(perm("123")))
    compare("§2 listed boxed meshes without an enclosed diagonal, lengths 1–4",
            ["1", "12", "21", "132", "213", "231", "312"],
            [compact(w) for k in range(1, 5) for w in symmetric_group(k)
             if not enclosed_diagonals(w)])
    for digits, expected in (("2143", ["2143", "3412"]), ("2413", ["2413", "3142"])):
        orbit = set()
        todo = [perm(digits)]
        while todo:
            p = todo.pop()
            if p not in orbit:
                orbit.add(p)
                inverse = tuple(p.index(i) + 1 for i in range(1, len(p) + 1))
                todo.extend((p[::-1], tuple(len(p) + 1 - x for x in p), inverse))
        compare(f"§4 orbit of boxed {digits}", expected, sorted(map(compact, orbit)))
    for digits, expected in (("2143", (1, 1, 2, 6, 23, 106)),
                             ("2413", (1, 1, 2, 6, 23, 104)),
                             ("3412", (1, 1, 2, 6, 23, 106)),
                             ("3142", (1, 1, 2, 6, 23, 104))):
        for n, count in enumerate(expected):
            compare(f"§§1,4 boxed {digits} avoiders, n={n}", count,
                    sum(avoids_box(w, perm(digits)) for w in symmetric_group(n)))
    for digits, bond, cell in (
        ("1432", 1, (2, 1)), ("4123", 1, (2, 3)), ("2143", 2, (1, 3)),
        ("3412", 2, (1, 1)), ("2341", 3, (2, 1)), ("3214", 3, (2, 3)),
    ):
        diagonals = enclosed_diagonals(perm(digits))
        compare(f"§5 boxed {digits}, printed pointless cell outside bond {bond}", cell,
                cell if (cell,) in diagonals and cell[0] != bond else None)
    certificate("15324", "1423", 1, "1534", [("1534", "2"), ("1524", "3")])
    certificate("24315", "2314", 3, "2415", [("2415", "3"), ("2315", "4")])
    certificate("42351", "3241", 3, "4251", [("4251", "3"), ("4351", "2")])
    certificate("51342", "4132", 1, "5132", [("5132", "4"), ("5142", "3")])
    box = sorted(boxed_cells(tau))
    column = [(2, y) for y in range(5)]
    row = [(x, 2) for x in range(5)]
    compare("Fig. 2 boxed 2413 cells", [(1,1),(1,2),(1,3),(2,1),(2,2),(2,3),(3,1),(3,2),(3,3)], box)
    compare("Fig. 2 vincular column", [(2,0),(2,1),(2,2),(2,3),(2,4)], column)
    compare("Fig. 2 bivincular row and column", [(0,2),(1,2),(2,0),(2,1),(2,2),(2,3),(2,4),(3,2),(4,2)],
            sorted(set(column + row)))
    tau = perm("15342")
    bivincular = {(1, j) for j in range(6)} | {(i, 1) for i in range(6)}
    diagonal = ((0, 1), (1, 0))
    compare("§5 boundary SE diagonal in the bivincular 15342 mesh", True,
            diagonal in enclosed_diagonals(tau, bivincular))
    compare("§5 same diagonal in boxed 15342", False, diagonal in enclosed_diagonals(tau))


def box123_examples():
    expected = (1, 1, 2, 5, 15, 51, 194, 810, 3675, 17935, 93481, 517129,
                3021133, 18559966, 119468349, 803213656, 5624984106, 40932781511)
    for n, count in enumerate(expected):
        compare(f"§6 boxed 123 avoiders, n={n}", count, box123_count(n))
        if n <= 7:
            compare(f"§6 boxed 123 by direct rectangles, n={n}", count,
                    sum(avoids_box(w, (1, 2, 3)) for w in symmetric_group(n)))
    count_box123_completions.cache_clear()


def interleaving_examples():
    certificate("24153", "2143", 2, "2153", [("2153", "4")])
    compare("Eq. 21, m=1 and empty even word", (1,), strict_interleaving((1,), ()))
    word = strict_interleaving(perm("231"), perm("21"))
    compare("Eq. 21, J_21(231)", (3, 4, 5, 2, 1), word)
    compare("§7 boxed 2143 occurrences in J_21(231)", 0, len(list(boxed_occurrences(word, perm("2143")))))
    compare("Eq. 22, odd-position entries", (3, 5, 1), word[::2])
    compare("Eq. 22, recovered input", (2, 3, 1), recover_input(word))
    for m in range(1, 9):
        checked = 0
        for pi in symmetric_group(m):
            witness = interleaving_witness(pi)
            if witness is None:
                raise SystemExit(f"MISMATCH | §7 m={m}, pi={pi} | expected a witness | found none")
            rho = tuple(x // 2 for x in witness[1::2])
            compare(f"m={m}, pi={pi}, rho={rho}, strict construction",
                    strict_interleaving(pi, rho), witness, show=False)
            compare(f"m={m}, pi={pi}, rho={rho}, boxed 2143", False,
                    boxed2143_by_extrema(witness), show=False)
            checked += 1
        compare(f"§7 inputs with a verified witness, m={m}", factorial(m), checked)


def box12_examples():
    compare("§8 boxed 12 shaded cells", [(1, 1)], sorted(boxed_cells((1, 2))))
    for n, coeffs in enumerate(box12_distributions(11)):
        if n <= 7:
            direct = [0] * len(coeffs)
            for w in symmetric_group(n):
                direct[len(list(boxed_occurrences(w, (1, 2))))] += 1
            compare(f"D_{n} insertion vs direct rectangles", direct, coeffs, show=False)
        if n == 3:
            compare("§8 D_3 coefficients, ascending degree", [1, 2, 3], coeffs)
        if n == 7:
            compare("§8 D_7 coefficients of degrees 10,11,12", [129, 26, 7], coeffs[10:13])
            compare("§8 D_7 log-concavity inequality", True, coeffs[11] ** 2 < coeffs[10] * coeffs[12])
        peak = coeffs.index(max(coeffs))
        unimodal = coeffs[:peak+1] == sorted(coeffs[:peak+1]) and coeffs[peak:] == sorted(coeffs[peak:], reverse=True)
        compare(f"§8 D_{n} unimodal", True, unimodal)


def verify_theorem():
    print("\n**COMPUTER-CHECKED** Theorem 3.2. The columns count hosts and distinct boxed occurrences.\n")
    print("| n | hosts | occurrences |\n|---|---:|---:|")
    for n in range(8):
        hosts = occurrences = 0
        for word in symmetric_group(n):
            rectangle = {hit for k in range(1, n + 1) for hit in boxed_selections(word, k)}
            restricted = set(interval_factors(word))
            if rectangle != restricted:
                hit = min(rectangle ^ restricted)
                raise SystemExit(f"MISMATCH | Thm 3.2 host={word}, (positions, pattern)={hit}"
                                 f" | rectangle={hit in rectangle} | interval={hit in restricted}")
            for k in range(1, n + 1):
                cells = boxed_cells(tuple(range(1, k + 1)))
                for p in combinations(range(1, n + 1), k):
                    hit = (p, standardize(values(word, p)))
                    compare(f"mesh vs rectangle host={word}, positions={p}", hit in rectangle,
                            respects_shading(word, p, cells), show=False)
            contains = any(tau == (2, 1, 4, 3) for _, tau in rectangle)
            compare(f"extrema test, host={word}", contains, boxed2143_by_extrema(word), show=False)
            compare(f"prefix test, host={word}", contains,
                    any(ends_in_box2143(word[:end]) for end in range(4, n + 1)), show=False)
            hosts += 1
            occurrences += len(rectangle)
        compare(f"Theorem 3.2 host count, n={n}", factorial(n), hosts, show=False)
        print(f"| {n} | {hosts} | {occurrences} |", flush=True)


if __name__ == "__main__":
    print("# Reproduction output\n\n**COMPUTER-CHECKED** comparisons with arXiv:2609.13764v1.\n")
    print("The middle column includes values implied by the printed examples. "
          "In §7 the expected number of inputs at each size is m! from the authors' "
          "statement that every input through m=8 has a witness.\n")
    print("| Example | Paper value or implication | Python |\n|---|---|---|")
    diagrams_and_certificates()
    box123_examples()
    interleaving_examples()
    box12_examples()
    verify_theorem()
