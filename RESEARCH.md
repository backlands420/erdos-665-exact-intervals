# Erdős #665: exact optimum on q^2-q <= n <= q^2+q+1, and C >= 2

**Status: partial.** A proper pairwise balanced design (PBD) on n points is a family of blocks of sizes between 2 and n-1 such that every pair of points is in exactly one block. Let f(n) be the largest possible minimum block size. The question (Erdős and Larson) is whether some constant C has f(n) > sqrt(n) - C for all large n. We do not settle it.

**Theorem 1.** For every prime power q >= 4 and n = q^2+s with -q <= s <= q+1:

| s | f(q^2+s) |
|---|---|
| -q | q-1 |
| -q+1 | q if a projective plane of order q-1 exists, otherwise q-1 |
| -q+2 | q-1 |
| -q+3, ..., -2 | q-2 |
| -1 | q-1 |
| 0, 1 | q |
| 2, ..., q-1 | q-1 |
| q | q |
| q+1 | q+1 |

**What is and is not new.** The upper bound in the main new row (s = -q+3, ..., -2) is essentially a corollary of a classification of linear spaces by L. M. Batten (1980), quoted below; our reviewer pointed this out to us. The rows s >= 0 were submitted by DavidDiazMerino (erdosproblemaday.com/submission/xc727d), with the construction from the site's July 2026 report; related classifications go back to Totten, de Witte and Batten. What we add is the application to this problem: the missing step that excludes blocks of q+2 points, the constructions for s < 0, the resulting exact values, Theorem 2, and a second proof of the main row for large q.

**Theorem 2.** limsup (sqrt(n) - f(n)) >= 2. So a constant C as in the question must satisfy C >= 2. On the other hand f(n) > sqrt(n) - 2 for every n in the union of the intervals [q^2-q, q^2+q+1], q a prime power, q >= 4. So C = 2 is best possible on that union.

*Proof of Theorem 2 from Theorem 1.* f(q^2-2) = q-2, and sqrt(q^2-2) - (q-2) -> 2. The second statement follows from the constructions below: they give at least q-2 for n < q^2, and at least q-1 for q^2 <= n <= q^2+q+1 < (q+1)^2. QED

## Input that is quoted
**(B)** (L. M. Batten, Linear spaces with line range {n-1,n,n+1} and at most n^2 points, J. Austral. Math. Soc. A 30 (1980) 215-228, Theorem on p. 216; we read the statement, not the proof.) For n >= 4 and p < n^2-1, every nontrivial linear space with p points and all line sizes in {n-1,n,n+1} is in an explicit list. The numbers of points in the list are at most n^2-n+2, or at least n^2-1, except for p = 11, 12, 13 and a possible (46,6,1) design with n = 7. (The families are planes of order n-2, n-1, n or n+1 less certain sets; we went through all of them.)

**(H)** (S. Houghten, L. Thiel, J. Janssen, C. Lam, There is no (46,6,1) block design, J. Combin. Des. 9 (2001) 60-71; a computer search.)

Used only for the second proof:

**(SS)** (S. S. Shrikhande and N. M. Singhi, On a problem of Erdős and Larson, Combinatorica 5 (1985) 351-358.) For every constant c and every sufficiently large n, a PBD on n points whose blocks all have size at least sqrt(n)-c embeds in a projective plane of order m, with m - sqrt(n) bounded in terms of c. Here "embeds" means: its points are the points of the plane outside a set D, and its blocks are the sets (line minus D) with at least 2 points. We know this statement (with order at most sqrt(n)+c+2) from descriptions of the abstract; we could not open the paper.

## Constructions (lower bounds), q >= 4
Delete a set D of r = q+1-s points from PG(2,q) and take the traces of the lines with at least 2 points left. This is a PBD, and it is proper. Lines are "short" if at most 1 point is left; they give no block. Let L be the line at infinity, K the q affine points (t,t^2), v the point at infinity of the vertical lines; K+v is an arc: no line has 3 of its points. Let M be another line.
- s = -q: D = L u M (2q+1 points). Every other line loses at most 2 points: q-1.
- s = -q+1: D = L u M minus one point of M not on L. M is short. Others lose at most 2: q-1.
- s = -q+2: D = L u M minus one point of each line, neither of them the common point. L and M are short: q-1.
- -q+3 <= s <= -2: D = L and r-(q+1) = -s points of K (2 <= -s <= q-3). L vanishes, every other line loses at most 1+2 points: q-2.
- s = -1: D = L and one affine point. Others lose at most 2: q-1.
- s = 0: D = L. s = 1: D = L minus a point. Others lose at most 1: q.
- 2 <= s <= q-1: D is part of the arc K+v: q-1. s = q: one point: q. s = q+1: nothing: q+1.
If a plane of order q-1 exists, it is a PBD on q^2-q+1 points with all blocks of size q.

## Upper bounds
**General bound.** If the minimum block size is k, then k(k-1) <= n-1: a point x outside a block B lies on |B| >= k blocks, one for each point of B, each with at least k-1 further points. This gives f <= q for q^2-q+1 <= n <= q^2+q, f <= q-1 for n = q^2-q, f <= q+1 for n = q^2+q+1.

**s = 2, ..., q-1, minimum at least q.** Impossible; short proof for completeness. Let r_x be the number of blocks through x and u_x the number of those with q+1 points.
- s <= q-2: the largest block has K(q-1) <= n-1 < (q+2)(q-1), so K <= q+1. From n-1 = r_x(q-1)+u_x and 0 <= u_x <= r_x we get r_x = q+1 and u_x = s for all x. The number of blocks of size q is (q^2+s)(q+1-s)/q, so q divides s(s-1); impossible for a prime power q, as s and s-1 are coprime and 0 < s-1 < s < q.
- s = q-1: now n-1 = (q+2)(q-1). If K = q+2, then every point outside the largest block B is only on blocks of size q, so all blocks but B have size q, and at a point of B, q-1 divides n-1-(q+1) = q^2-3, that is, q-1 divides 2; impossible. If K <= q+1, then each point has (r_x,u_x) = (q+2,0) or (q+1,q-1), so it is on q+2 or 2 blocks of size q. If a points are of the first kind, the number of blocks of size q is (2n+qa)/q, so q divides 2n = 2(q^2+q-1); impossible.

**s = -q+1, minimum q.** Equality holds in the general bound, so every block has q points (a block B with more than q points would need |B|(q-1) <= n-1 = q(q-1)) and every point is on q blocks: a projective plane of order q-1.

**s = -q+2, ..., -1, minimum at least q.** This is impossible for q >= 4. For the largest block size K, K(q-1) <= n-1 <= q^2-2 < (q+2)(q-1), so K <= q+1. If r_x blocks pass through x and u_x of them have q+1 points, then n-1 = r_x(q-1)+u_x with 0 <= u_x <= r_x. As q(q-1) < n-1 < (q+1)(q-1), r_x <= q, and r_x <= q-1 would give n-1 <= (q-1)q. So r_x = q for all x, and u_x = n-1-q(q-1) >= 1, so there is a block with q+1 points; a point outside it has r_x >= q+1, a contradiction. Hence f <= q-1.

**s = -q+3, ..., -2, minimum at least q-1.** Impossible, so f <= q-2. (The range is empty for q = 4; let q >= 5.) First, no block has more than q+1 points: a point outside a largest block, of size K, gives K(q-2) <= n-1 <= q^2-3 < (q+3)(q-2), so K <= q+2; and K = q+2 needs n-1 >= q^2-4, that is s = -3 or s = -2. Let B be a block with q+2 points.
- s = -3 (so q >= 6): equality holds, so all points outside B are only on blocks of size q-1, and all blocks but B have size q-1. At a point of B, q-2 divides n-1-(q+1) = q^2-q-5 = (q-2)(q+1)-3, so q-2 divides 3; impossible.
- s = -2: n-1 = (q+2)(q-2)+1, so every point outside B is on exactly q+2 blocks, all meeting B, of which one has size q and the others q-1. The blocks of size q partition the n-(q+2) = q^2-q-4 points outside B into sets of q-1. So q-1 divides 4, q = 5, and there are 4 blocks of size 5. At a point y of B on r blocks, u of them of size 5, u+3(r-1) = 22-6 = 16, so u >= 1. The 7 points of B need at least 7 blocks of size 5 (each meets B in one point); a contradiction.

So all block sizes are in {q-1,q,q+1}, and q^2-q+3 <= n <= q^2-2. By (B) with n = q there is no such space, except possibly on 46 points with q = 7, which (H) excludes. (For q >= 5 the values 11, 12, 13 are outside the range.) QED

## Second proof of the last row, for large q, from (SS)
As q > sqrt(n), all blocks have size at least sqrt(n)-1, and (SS) gives a plane of order m = q+O(1) and D with |D| = r = m^2+m+1-n. A line is short if at least m of its points are in D; every other line meets D in at most m+1-(q-1) = m+2-q points. As n > q^2-q+1, m >= q.

*(a) m = q.* Then q+3 <= r <= 2q-2, and a line that is not short meets D in at most 2 points. If some d in D were on no short line, then r <= 1+(q+1) = q+2, a contradiction. So the short lines cover D. One line has at most q+1 < r points, so there are at least two short lines, and r >= q+q-1 = 2q-1, a contradiction.

*(b) m = q+1.* In terms of m, n = (m-1)^2+s with -m+4 <= s <= -2, so 3m+2 <= r = 3m-s <= 4m-4. A line that is not short meets D in at most 3 points. A point of D on no short line would give r <= 1+2(m+1) = 2m+3 < r. So the short lines cover D. Three lines have at most 3m+1 < r points in all; so there are at least four short lines L1, ..., L4. Each has at most one point outside D. The at most 4 points of the Li outside D and the at most 6 points where two of them meet lie on at most 10(m+1) lines. For large m another line exists; it meets the Li in four different points of D, so it is short and has at least m points in D. There are at least m^2+m+1-10(m+1) such lines. Two different lines have at most one common point, so m of them have at least m*m - m(m-1)/2 > m^2/2 points in D; but r <= 4m. A contradiction for large m.

*(c) m >= q+2.* Let x be a point outside D (a point of the design). The blocks through x have at least q-2 further points each, so there are at most (n-1)/(q-2) <= (q^2-3)/(q-2) < q+3 of them (as (q+3)(q-2) = q^2+q-6 > q^2-3 for q > 3). So at least m+1-(q+2) >= 1 lines through x are short, and x is their only point outside D. Different x give different lines, so there are at least n > m^2/2 short lines, and as in (b) more than m^2/2 points of D. But r = m^2+m+1-n = O(m), as m = sqrt(n)+O(1). A contradiction for large q. QED

## Checks
`check.py` (Python, standard library, seconds) builds PG(2,q) for q = 5, 7, 11, 13, makes the deletion for each of the 2q+2 values of s, and confirms the size of D, the minimum block (q-1 for s = -q+1, the construction without a plane of order q-1) and f > sqrt(n)-2; for q = 5, 7 also that every pair is in exactly one block. The upper bounds are proved by hand and from the quoted theorems; no computer has checked them.

## Review
A separate AI agent, without access to our reasoning, reviewed the first version, which proved Theorem 1 only for large q from (SS). It found no error, found Batten's paper, and supplied the step excluding blocks of q+2 points and the proof for s = 2, ..., q-1; we rechecked these by hand, and read Batten's statement ourselves. Its own heuristic search for deletion sets in planes of order 5, 7 and 11 found minimum block q-1 only at s = -q+2 and s = -1, as the theorem says. The proofs of (B), (H) and (SS) were not checked. No human has checked the mathematics.

## Novelty and limits
We searched the web, arXiv and GitHub on 22 December 2026. The main upper bound is close to Batten's theorem, as said above. We found no explicit statement of these values of f or of C >= 2, but both are easy consequences of old results and may be known. A public note (github.com/lean4human/L4H-20261215-073907-96AB-PairwiseBalancedDesignsWithBoundedBlockSizeDeviation, issue 2) reduces the question, also with (SS), to planes of bounded order gaps with a sparse point set; it does not give exact values in the part we read. We did not read erdosproblems.com. The theorem says nothing about n outside the intervals, which is where the difficulty of the question lies. The work was done with AI (Claude, Anthropic).
