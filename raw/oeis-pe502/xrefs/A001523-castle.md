# Cross-link draft — A001523 (stacks) as the castles with as many blocks as their height

Status: SUBMITTED 2026-11-26 (A001523 #136–#137), in review; OEIS.md, stage 1.
Execution notes (field map, signature format, scope): see ../SUBMISSION-NOTES.md.
Checked against the live OEIS entry A001523 on 2026-11-26 (revision #135, May 30 2026).

## Edits (lines to add)

All additions; nothing existing is changed.

**COMMENTS** (append after the last comment):

```
For n >= 1, a(n) is also the number of castle polyominoes with n cells whose number of blocks equals their height, of any height and without the rule that the number of blocks is even (Project Euler, Problem 502: Counting Castles): the column heights c(1), ..., c(w) form a composition of n and the blocks are the maximal horizontal runs of cells, so each of the max(c) rows holds at least one block, and exactly one when c(1), ..., c(w) is weakly unimodal, that is, when the castle is a stack as in the first comment. - _Chaz Reid_, Nov 26 2026
```

**LINKS** (insert in alphabetical order, after Flórez, Ramírez, and Villamizar and before
Rhoades):

```
Project Euler, <a href="https://projecteuler.net/problem=502">Problem 502: Counting Castles</a>.
```

**FORMULA** (append after Gus Wiseman's line, the last):

```
Conjecture: a(n) - a(n-1) = A342528(n-1) for n >= 2. - _Chaz Reid_, Nov 26 2026
```

**CROSSREFS** (A342528 joins the last Cf. line in numeric order, unsigned; OEIS entry A001523
already says "The complement is counted by A115981."):

Old:

```
Cf. A107429, A156253, A332285, A332294, A332577, A332642, A332669.
```

New:

```
Cf. A107429, A156253, A332285, A332294, A332577, A332642, A332669, A342528.
```

## The comment and the existing OEIS entry A001523

The first comment on OEIS entry A001523, "a(n) counts stacks of integer-length boards of total
length n where no board overhangs the board underneath", describes the same set of objects: a stack
is a castle with one block per row. The entry also has the weakly unimodal compositions, and it
links Flórez, Ramírez, and Villamizar on restricted bargraphs. A comment that only renamed stacks as
convex castles would repeat the first comment, so this one adds the castle's own statistic: among
all castles with n cells, the stacks are exactly those with the fewest blocks, as many as their
height. OEIS entry A115981 gets the complementary comment (`A115981-castle.md`).

## Proof of the comment

A castle with n cells is a composition (c(1), ..., c(w)) of n; its blocks are the maximal runs of
cells in each row, so the number of blocks is c(1) + Sum_{i=2..w} max(0, c(i) - c(i-1)). Row r,
for 1 <= r <= h = max(c), consists of the columns with c(i) >= r, which is nonempty, so it holds at
least one block, and the castle has at least h blocks. It has exactly h blocks when every row is a
single run of columns, which holds for every r exactly when (c(i)) is weakly unimodal.

## The conjecture in the formula line

The formula line says `a(n) - a(n-1) = A342528(n-1)` for n >= 2, where a(n) = A001523(n) counts
the stacks with n cells and A342528(m) counts the compositions of m whose odd-position parts and
even-position parts each weakly decrease. Half of it is proved; the equality is a numerical match
with no proof, which is why the line begins "Conjecture:".

- **Proved part:** `a(n) - a(n-1)` counts the stacks with n cells whose first column is taller
  than 1. Putting a height-1 column in front of a stack with n-1 cells gives a stack with n cells
  whose first column has height 1, and each such stack arises exactly once, so they number a(n-1).
- **Unproved part:** that this count equals A342528(n-1). The OEIS b-files of A001523 and A342528
  agree with it for n = 2..1001 (checked 2026-11-26), and it fails at n = 1 (left side 0,
  A342528(0) = 1). Neither this draft nor the castles wiki has a proof.
- **Wiki record:** the castles wiki page `wiki/pages/prime-convex-castles.md`, section "The first
  difference is A342528", records the same match by computation, without a proof.
- **OEIS cross-references today:** A342528 is not in the CROSSREFS of OEIS entry A001523, and
  A001523 is not in the CROSSREFS of OEIS entry A342528. The CROSSREFS edit above adds A342528 to
  OEIS entry A001523.

## Verification

Enumeration of all compositions of n <= 20 (2026-11-26, terms from the live OEIS b-files): blocks
>= height for every castle, with equality exactly for the weakly unimodal ones; the castles with
blocks = height number A001523(n), and those with more blocks than height A115981(n). The
conjecture holds for n <= 20 in the script below, and for n = 2..1001 against the live OEIS
b-files of A001523 and A342528.

```python
def comps(n):
    if n == 0: yield (); return
    for f in range(1, n + 1):
        for r in comps(n - f): yield (f,) + r
A001523 = [1,1,2,4,8,15,27,47,79,130,209,330,512,784,1183,1765,2604,3804,5504,7898,11240]
A115981 = [0,0,0,0,0,1,5,17,49,126,303,694,1536,3312,7009,14619,30164,61732,125568,254246,513048]
A342528 = [1,1,2,4,7,12,20,32,51,79,121,182,272,399,582,839,1200,1700,2394,3342]
assert all(A001523[n] - A001523[n-1] == A342528[n-1] for n in range(2, 21))
for n in range(1, 21):
    eq = gt = 0
    for c in comps(n):
        b, h, m = c[0] + sum(max(0, c[i] - c[i-1]) for i in range(1, len(c))), max(c), c.index(max(c))
        unimodal = all(c[i] >= c[i-1] for i in range(1, m + 1)) and all(c[i] <= c[i-1] for i in range(m + 1, len(c)))
        assert b >= h and (b == h) == unimodal
        eq += b == h; gt += b > h
    assert eq == A001523[n] and gt == A115981[n]
print("ok")
```
