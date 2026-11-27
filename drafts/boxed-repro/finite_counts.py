"""Integer enumerations for the finite benchmarks in sections 6, 7 and 8."""

from functools import lru_cache


@lru_cache(maxsize=None)
def count_box123_completions(state):
    """Count continuations of a prefix, up to relabeling the unused letters.

    For an unused endpoint y and an earlier letter a < y, let h count letters
    strictly between a and y in value that occurred after a. Appending y now
    makes a boxed 123 starting at a exactly when h == 1.

    Number unused letters from 0 in increasing order. Gap g precedes unused
    letter g. For each y we store the gaps of the starts with h == 0 (a bit
    mask) and the rightmost gap of any start with h == 1 (encoded as gap+1,
    or 0 if absent). The latter suffices because every update removes a prefix
    of those gaps. A zero in y's own gap can never change to a one.
    """
    if not state:
        return 1
    total = 0
    for x, (_, rightmost_one) in enumerate(state):
        if rightmost_one:
            continue
        child = list(state[:x])
        through_x = (1 << (x + 1)) - 1
        for y in range(x + 1, len(state)):
            zeros, one = state[y]
            # Old starts below x gain one. Ones above x survive and move
            # left one gap when x is removed from the unused alphabet.
            if one > x + 1:
                one -= 1
            else:
                one = (zeros & through_x).bit_length()
            if one == y:
                # The offending start is now in y's own gap. No remaining
                # letter can intervene in value to make y legal later.
                break
            zeros = (zeros & ~through_x) >> 1
            if x < y - 1:
                zeros |= 1 << x  # x starts a fresh rectangle
            child.append((zeros, one))
        else:
            total += count_box123_completions(tuple(child))
    return total


def box123_count(n):
    return count_box123_completions(((0, 0),) * n)


def ends_in_box2143(prefix):
    """Can the last entry d end a boxed 2143 in this distinct-letter prefix?"""
    d = prefix[-1]
    below, above = 0, None
    below_pos = above_pos = -1
    for i in range(len(prefix) - 2, -1, -1):
        a = prefix[i]
        if below < a < d:
            # No intervening value is between a and d. Only the largest
            # value below a and the smallest above d could serve as b,c.
            if 0 <= below_pos < above_pos:
                return True
            below, below_pos = a, i
        elif a > d and (above is None or a < above):
            above, above_pos = a, i
    return False


def interleaving_witness(pi):
    """Try even values in each gap. Appending entries cannot clear a prefix box."""
    odds = tuple(2 * x - 1 for x in pi)

    def complete(prefix, available, gap):
        if not available:
            return prefix
        for even in available:
            with_even = prefix + (even,)
            if ends_in_box2143(with_even):
                continue
            with_odd = with_even + (odds[gap],)
            if ends_in_box2143(with_odd):
                continue
            rest = tuple(x for x in available if x != even)
            witness = complete(with_odd, rest, gap + 1)
            if witness is not None:
                return witness
        return None

    return complete(odds[:1], tuple(range(2, 2 * len(pi), 2)), 1)


def boxed2143_by_extrema(word):
    """Independently check a completed witness using its potential extrema b,c."""
    for i, b in enumerate(word):
        for j in range(i + 1, len(word)):
            c = word[j]
            if c - b < 3 or any(b < x < c for x in word[i+1:j]):
                continue
            # Only the nearest in-range neighbor on each side can be a,d.
            a = next((x for x in reversed(word[:i]) if b < x < c), None)
            d = next((x for x in word[j+1:] if b < x < c), None)
            if a is not None and d is not None and a < d:
                return True
    return False


def box12_distributions(limit):
    """§8 maximum insertion, aggregating parents with the same stack depths.

    heights[t] counts the right-to-left maxima of the first t entries. On
    appending a letter, the surviving old maxima form the bottom of the
    old monotone stack. Thus heights[t+1]-1 tells how many survive.
    """
    parents = {(0,): {0: 1}}
    for n in range(limit + 1):
        totals = [0] * (n * n // 4 + 1)
        for counts in parents.values():
            for degree, count in counts.items():
                totals[degree] += count
        yield totals
        if n == limit:
            return
        children = {}
        for heights, counts in parents.items():
            for t, increment in enumerate(heights):
                # Insert the maximum after the first t letters. The new
                # prefix stack starts with that maximum, followed by the
                # surviving maxima pushed strictly after t.
                child = list(heights[:t+1])
                child.append(1)
                old_survivors = heights[t]
                for depth in heights[t+1:]:
                    old_survivors = min(old_survivors, depth - 1)
                    child.append(1 + depth - old_survivors)
                distribution = children.setdefault(tuple(child), {})
                for degree, count in counts.items():
                    new_degree = degree + increment
                    distribution[new_degree] = distribution.get(new_degree, 0) + count
        parents = children
