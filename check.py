"""Checks the constructions of RESEARCH.md in PG(2,q), q prime. Python standard library."""
from itertools import combinations
def plane(q):
    P = [(1, a, b) for a in range(q) for b in range(q)]+[(0, 1, a) for a in range(q)]+[(0, 0, 1)]
    return P, [frozenset(p for p in P if sum(x*y for x, y in zip(l, p)) % q == 0) for l in P]
def claimed(q, s):          # n = q^2+s
    if s == q+1: return q+1
    if s in (0, 1, q): return q
    if 2 <= s <= q-1 or s in (-1, -q, 1-q, 2-q): return q-1
    return q-2              # 3-q <= s <= -2
for q in (5, 7, 11, 13):
    P, L = plane(q); inf = next(l for l in L if (0, 1, 0) in l and (0, 0, 1) in l)
    par = [(1, t, t*t % q) for t in range(q)]; vert = (0, 0, 1)
    M = next(l for l in L if (1, 0, 0) in l and (0, 1, 0) in l)          # second line, y = 0
    for s in range(-q, q+2):
        r = q+1-s
        if r <= 1: D = P[:r]
        elif s == 1: D = sorted(inf-{vert})                              # line minus a point
        elif s == 0: D = inf
        elif s >= 2: D = ([vert]+par)[:r]                                # part of a conic
        elif s == -1: D = inf | {(1, 0, 0)}
        elif s == -q: D = inf | M
        elif s == 1-q: D = (inf | M)-{(1, 0, 0)}
        elif s == 2-q: D = (inf | M)-{(1, 0, 0), vert}
        else: D = inf | set(par[:r-q-1])                                 # line and part of a conic
        D = set(D); X = [p for p in P if p not in D]; n = len(X); assert len(D) == r and n == q*q+s
        B = [l-D for l in L if len(l-D) >= 2]
        if q <= 7:
            assert sorted(tuple(sorted(e)) for b in B for e in combinations(b, 2)) == sorted(tuple(sorted(e)) for e in combinations(X, 2))
        f = min(map(len, B)); assert f == claimed(q, s) and max(map(len, B)) < n, (q, s, f)
        assert (f+2)**2 > n                                              # f > sqrt(n)-2
    print("q =", q, "all", 2*q+2, "orders from q^2-q to q^2+q+1: construction attains the claimed value")
