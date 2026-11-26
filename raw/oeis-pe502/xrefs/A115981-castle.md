# Cross-link draft — A115981 (compositions that are not stacks) as the castles with more blocks than their height

Status: DRAFT for Chaz to submit. Submit after, or together with, the A001523 comment
(`A001523-castle.md`), which it refers to.
Execution notes (field map, signature format, scope): see ../SUBMISSION-NOTES.md.
Checked against the live entry 2026-11-26 (A115981 revision #23, Feb 16 2025).

## Edits (lines to add)

All additions; nothing existing is changed.

**COMMENTS** (append after Gus Wiseman's comment):

```
For n >= 1, a(n) is also the number of castle polyominoes with n cells that have more blocks than their height, of any height and without the rule that the number of blocks is even (Project Euler, Problem 502: Counting Castles): the column heights form a composition of n and the blocks are the maximal horizontal runs of cells; every castle has at least as many blocks as its height, with equality exactly for the stacks counted by A001523. - _Chaz Reid_, Mon DD YYYY
```

**LINKS** (the b-file first, then Project Euler before Weisstein, the only link, in
alphabetical order by author):

```
Chaz Reid, <a href="/A115981/b115981.txt">Table of n, a(n) for n = 0..3306</a>
Project Euler, <a href="https://projecteuler.net/problem=502">Problem 502: Counting Castles</a>.
```

No CROSSREFS: the entry already says "The complement is counted by A001523."

## What the entry already has, and what this adds

The name, "compositions of n which cannot be viewed as stacks", and the formula
`a(n) = A011782(n) - A001523(n)` describe the same set. The comment adds the castle statistic that
separates it from its complement: these are the castles with n cells that need more blocks than
rows.

## Proof and verification

See `A001523-castle.md`: blocks >= height for every castle, with equality exactly for the weakly
unimodal column heights. The enumeration there checks the count against A115981 for n <= 20
(2026-11-26).

## b-file (`b115981.txt`, n = 0..3306)

The terms come from the formula on OEIS entry A115981, `a(n) = A011782(n) - A001523(n)`, with A001523 computed from
Michael Somos's g.f. `1 + (Sum_{k>0} -(-1)^k x^(k(k+1)/2))/(Product_{k>0} (1-x^k))^2`. The file
stops at n = 3306, whose line is exactly 1000 characters: the OEIS b-file guidelines say "The lines
of a b-file should not generally exceed 1000 characters in length" (https://oeis.org/wiki/B-files,
read 2026-11-26), and the terms grow like 2^(n-1). Checked 2026-11-26: every term equals 2^(n-1)
minus Alois P. Heinz's A001523 b-file, the first 33 equal the live data, and the file is ASCII
with LF line ends and a trailing newline. Run `python3 gen.py > b115981.txt` (about 2 seconds).

```python
import sys
# b115981.txt: n, A011782(n) - A001523(n), for every n whose line fits in 1000 characters.
N = 3400
p = [1] + [0] * N                    # partition numbers, by Euler's pentagonal recurrence
for n in range(1, N + 1):
    s, k = 0, 1
    while k * (3 * k - 1) // 2 <= n:
        sign = 1 if k % 2 else -1
        s += sign * p[n - k * (3 * k - 1) // 2]
        if k * (3 * k + 1) // 2 <= n:
            s += sign * p[n - k * (3 * k + 1) // 2]
        k += 1
    p[n] = s
pp = [sum(p[i] * p[n - i] for i in range(n + 1)) for n in range(N + 1)]   # 1/(x;x)_inf^2
a = [1] + [0] * N                    # A001523, Somos's g.f.
k = 1
while k * (k + 1) // 2 <= N:
    t, sign = k * (k + 1) // 2, (1 if k % 2 else -1)
    for n in range(t, N + 1):
        a[n] += sign * pp[n - t]
    k += 1
out = sys.stdout
for n in range(N + 1):
    line = f"{n} {(2 ** (n - 1) if n else 1) - a[n]}"
    if len(line) > 1000:
        break
    out.write(line + "\n")
```
