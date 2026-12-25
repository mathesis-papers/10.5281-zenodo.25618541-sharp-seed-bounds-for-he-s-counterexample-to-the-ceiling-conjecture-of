"""Exact checks for the four normal forms and the two seed bounds."""
from collections import defaultdict
from itertools import combinations_with_replacement as multisets


def C(n):
    return (3*n + 7) // 8


def H(term, n):
    s, a, b = term
    return n - s - C(n-a) - C(n-b)


def terms(x, y):
    return ((0, *x), (4, *x), (2, *y), (6, *y))


rows = [terms(x, y) for x, y in [
    ((1, 2), (6, 7)), ((6, 7), (1, 2)),
    ((1, 7), (2, 6)), ((2, 6), (1, 7))]]
N = range(1, 33)
V = {t: [C(H(t, n)) for n in N]
     for s in range(8) for a, b in multisets(range(1, 9), 2)
     for t in [(s, a, b)]}
D = defaultdict(list)
for x, y in multisets(V, 2):
    w = [u+v for u, v in zip(V[x], V[y])]
    D[tuple(t-w[0] for t in w)].append((x, y))
answers = set()
for p in D:
    q = tuple(C(n)-C(1)-t for n, t in zip(N, p))
    for left in D[p]:
        for right in D.get(q, ()):
            row = tuple(sorted(left + right))
            answers.add((row, C(1)-sum(V[t][0] for t in row)))
assert len(V) == 288 and sum(map(len, D.values())) == 41616
assert answers == {(tuple(sorted(row)), 0) for row in rows}
print("288 terms, 41616 pairs, 32 inputs. Four forms with constant zero.")


def bounds(row, c):
    # The allowed integer translations are independent between terms.
    for t in row:
        m = min(H(t, n) for n in range(c+1, c+9))
        yield ((8-m)//8, (c-H(t, c+1))//8)


def constants(c):
    if c < 7:
        return []
    result = set()
    for row in rows:
        intervals = list(bounds(row, c))
        if all(a <= b for a, b in intervals):
            lo, hi = map(sum, zip(*intervals))
            result.update(-3*t for t in range(lo, hi+1))
    return sorted(result)


for row in rows:
    values = [tuple(H(t, n) for t in row) for n in (8, 16)]
    assert 0 in values[0] and min(values[1]) <= 0 and max(values[1]) <= 8
    print(row, "indices at 8 and 16", values)
for c in range(7, 17):
    print(c, "seeds allow constants", constants(c))
    assert (0 in constants(c)) == (c == 16)
assert not constants(7) and constants(8) == [-6, -3]
assert H(rows[3][3], 18) == 0
assert [min(H(t,n) for n in range(19,27)) for t in rows[3]] == [7,3,5,1]
print("The fourth form needs exactly 18 initial values.")


def generate(c, shifts):
    R = [None] + [C(n) for n in range(1, c+1)]
    for n in range(c+1, 10001):
        indices = [n-s-R[n-a]-R[n-b]+8*t
                   for (s, a, b), t in zip(rows[0], shifts)]
        assert all(1 <= h < n for h in indices)
        R.append(sum(R[h] for h in indices) - 3*sum(shifts))
        assert R[n] == C(n)
    print(c, "seeds, constant", -3*sum(shifts), "match through n = 10000")


generate(16, (0, 0, 0, 0))
generate(8, (0, 1, 0, 1))
