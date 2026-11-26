# Castles wiki — OEIS open threads & TODO

A running tracker of pending human actions (OEIS submissions, ingestion queue,
housekeeping) for the PE 502 castles wiki. This is a **hand-maintained** file (not a
generated artifact and not a wiki page — it lives at the repo root, outside
`wiki/pages/`, so it does not appear in the index).

Research and seminar ideas live in `IDEAS.md`; this file holds the human-action and
pipeline checklists.

Convention: `[ ]` open · `[~]` in progress · `[x]` done. Link wiki pages as
`wiki/pages/<slug>.md`.

---

## OEIS submissions (human action — drafts in `raw/oeis-pe502/`)

**Procedure.**

- The OEIS allows **3 open edits at a time**, and each takes days to review. Stage 1 lists
  the open edits. When one is approved, move it to *Done* with its revision number, the
  approval date and any change the editor made, then submit the top item of stage 2.
- An entry takes one open edit at a time: a follow-up edit to an entry in stage 1 waits for
  that edit's approval.
- Keep stages 2 to 4 stocked while waiting: draft the top of stage 3 into stage 2, and give
  each stage-4 candidate a verdict (stage 3, or *Skipped* with the reason).
- A tool may run the verification scripts, check offsets against the live entries and
  format data; only a person rewrites the draft prose, signs it and submits
  (`raw/oeis-pe502/SUBMISSION-NOTES.md` §4). Signatures use a two-digit day (`Oct 04 2026`).
- Editors' changes so far, to follow in new drafts: links go in alphabetical order by
  author, after the b-file and before the Index link (Stefano Spezia, A160747); a formula
  line is the bare formula, with at most a citation in parentheses, and any explanation goes
  in a comment (Sean A. Irvine removed the words after the Narayana-numerator formulas on
  A160747 and A063490); subscripts are written as arguments, `R(2*j)` and `P(j-1)` for
  `R_{2j}` and `P_{j-1}` ("In general R(k) works better than R_k", Sean A. Irvine, A283595);
  additions to the cross-references are not signed, and a new A-number joins an existing Cf.
  line ("You don't need to sign additions to the cross-references field. (that practice is
  historical)", Andrew Howroyd, A003410).
- The OEIS status of each castle sequence (known / interlink / novel-candidate / unchecked)
  is kept in *Search record* at the end of this file; the wiki's `castle-sequence-catalog`
  lists the sequences and the entries they equal, with no status.

**Next step (2026-11-26).** All 3 slots are in use: the A001523 edit (#136–#137) from this
queue, and A006967 (#118–#121) and A000104 (#88–#91), two submissions outside it, all submitted
Nov 26. The next free slot takes the top of stage 2, the A115981 comment and b-file. Checked
2026-11-26: every stage-2 target is at the revision its draft was checked against (A115981 #23,
A283595 #45, A283667 #13); the blocks-against-height count matches the A115981 b-file for
`n <= 20`; the `F(w,3)` terms, g.f., recurrence and closed form agree with the live A146559 and
A107920 b-files, and the terms, the odd-block companion and the signed difference have no match.

### 1. In review (max 3)

- [~] **A001523 castles with as many blocks as rows** (submitted 2026-11-26, #136–#137). One
  comment, signed Nov 26 2026, after the comment on Auluck's typo: the castles with `n` cells
  whose number of blocks equals their height are the stacks, since every row holds at least one
  block and exactly one when the column heights are weakly unimodal. The PE 502 link, after
  Flórez, Ramírez, and Villamizar and before Rhoades. The formula
  `Conjecture: a(n) - a(n-1) = A342528(n-1) for n >= 2.`, signed Nov 26 2026, after Gus
  Wiseman's line, checked for `n <= 1001` against the A001523 and A342528 b-files. A342528
  appended to the last Cf. line, unsigned,
  `Cf. A107429, A156253, A332285, A332294, A332577, A332642, A332669, A342528.`:
  `raw/oeis-pe502/xrefs/A001523-castle.md` (checked by the draft's script).

### 2. Ready to submit (drafted and checked, in order)

- [ ] **A115981 castles with more blocks than rows** (it refers to A001523, whose edit is in
  stage 1): the complementary comment, the PE 502 link (before Weisstein), and a b-file for
  `n = 0..3306` from the formula on OEIS entry A115981, `A011782(n) - A001523(n)`, the last line within the
  OEIS limit of 1000 characters: `raw/oeis-pe502/xrefs/A115981-castle.md`.
- [ ] **New sequence `F(w,3)`**, the even-block castles of width `n` and height 3,
  `0, 0, 3, 21, 89, 307, …` (no match, nor for the odd-block companion, 2026-11-26): the
  factored g.f., the order-6 recurrence, `a(n) = (3^n − 2^(n+1) + A146559(n+1) +
  A107920(n))/2`, the width-3 example, a linear-time Python program from the definition,
  `Cf. A001047, A038505, A107920, A146559`. Standalone: the array (stage 3) can follow it:
  `raw/oeis-pe502/new-sequence-F3.md` (`wiki/pages/new-sequence-fw3.md`).
- [ ] **A283595 castles, column g.f. over `R(2k+2)`, trinomial form** (the column g.f. edit
  is approved, #45): one comment, `T(n,k)` = castles of width `n+1` and height `k+1` whose
  first column has height 1 and whose neighboring columns differ in height by at most 1; the
  PE 502 link; one formula block, `R(k)*R(k+1) = R(2*k+2) + z^(k+1)`, the column g.f.
  `z^k/(R(2*k+2) + z^(k+1))` and, for `k <= n <= 2*k`, `T(n,k) = A027907(n,n+k) +
  A027907(n,n+k+1) - A027907(n,n+k+2) - A027907(n,n+k+3)`; and A027907 in the Cf. line. The
  formulas go in without a novelty claim, since bounded-height path g.f.s are classical:
  `raw/oeis-pe502/xrefs/A283595-castles.md` (`wiki/pages/1-smooth-castles.md` §3.3, §3.7).
- [ ] **A283667 closed form** (A283595's diagonal `T(2n,n)`; independent of the A283595
  edit): the entry has only a recursion and an asymptotic; one formula line,
  `a(n) = A027907(2*n,3*n) + A027907(2*n,3*n+1) - A027907(2*n,3*n+2) - A027907(2*n,3*n+3)`,
  checked against all 1280 b-file terms, and A027907 in the Cf. line:
  `raw/oeis-pe502/xrefs/A283667-closed-form.md` (`wiki/pages/1-smooth-castles.md` §3.7).

### 3. Needs a draft (verified, worth submitting; in submission order)

- [ ] **A094706** (Convolution of Pell(n) and 2^n; the entry has no comments): the Pell
  castles (exact height 3, first column 1, neighboring columns differing by at most 1) of
  width `w` number `A094706(w − 2) = P⋆_w − 2^{w−1}` (`P⋆_w` the Pell numbers), proved by
  the g.f. `x³/((1−2x−x²)(1−2x))` (`wiki/pages/pell-castle.md`). The formula
  `a(n) = A283595(n+1, 2)` and `Cf. A283595` are live (A094706 #73, Nov 25 2026;
  `wiki/pages/1-smooth-castles.md`).
- [ ] **A077868**: two castle readings and the bijection between them. Spaced Fibonacci
  castles (height-2 columns at least 3 apart) of width `w` number `A077868(w − 1)`; tree
  castles of height 2 with area `A` (cells) number `A077868(A − 2)`; the domino-boundary map
  matches the Fibonacci castles with `w + 1` cells to the spaced castles of width `w`.
  Brute-force verified 2026-10-04
  (`wiki/pages/fibonacci-castles-sub-families.md`, `wiki/pages/tree-castle-by-area.md`).
- [ ] **A049703**: balanced Fibonacci castles of width `w` number `A005598(w)/2 = A049703(w)`
  (towers balanced, i.e. finite Sturmian); the entry is defined only as `A005598(n)/2`, with
  no combinatorial reading. Brute-force verified `w ≤ 15`, 2026-10-04
  (`wiki/pages/fibonacci-castles-sub-families.md`).
- [ ] **A106514**: the 1-smooth castles of exact height 3 (free first column) of width `w`
  number `A106514(w − 1)`, g.f. `x(1−x)/((1−2x)(1−2x−x²))`, proved; the entry has
  only convolution and eigensequence comments (`wiki/pages/pell-castle.md`). The same
  castles are the Mersenne castles of height 3, whose neighboring heights are in ratio 1, 2
  or 3/2 (a unison, an octave or a fifth), since on the heights 1, 2, 3 those are the steps
  of at most 1 (`wiki/pages/mersenne-castles.md`); the comment can give both readings.
- [ ] **The PE 502 count `F(w,h)` as an array, and its column `w = 3`** (OEIS rolls a
  two-parameter family into one array entry, with notable rows and columns as their own
  entries, cf. A217883 "Column 2 is A202882(n+1)"; the row `h = 3` is in stage 2). In order:
  - [ ] **Array `F(w,h)`**: even-block castles of width `w` and exact height `h`, square
    array read by antidiagonals (keyword `tabl`), with the general formula
    `F(w,h) = ½[h^w − (h−1)^w + P(h−2,w) − P(h−1,w)]`, the PE 502 link, the table in the
    Example section, and Cf. the all-parity array A047969 (`h^w − (h−1)^w`; A343237 is its
    transpose), row 2 = A038505(w+1) and row 3 = the stage-2 `F(w,3)` entry. Not on OEIS in
    either antidiagonal order (searched
    2026-10-04). **Draft not written.**
  - [ ] **Column `w = 3`, `F(3,h)`** = `0, 6, 3, 31, 10, 76, 21, 141, 36, 226, …`: `C(h,2)` at
    odd `h`, `5·C(h,2) + 1` at even `h` (`wiki/pages/sum-of-three-cubes-castles.md`). No match
    (searched 2026-10-31). **Draft not written.** The halves and the odd-block column, for
    the draft: the odd half is `F(3, 2m+1) = A014105(m)` (second hexagonal numbers); the
    even half is `F(3,2m) = 10m^2 − 5m + 1` (`6, 31, 76, 141, …`, no match 2026-10-31); and
    `odd(3, 2n+1) = A080860(n)` (`10n^2 + 5n + 1`), an interlink.
- [ ] **Tower-spacing new sequences** (`wiki/pages/tower-spacing-castles.md`): the six
  unfiled cells `(h,g)` for `h in {5,6}`, `g in {4,5,6}` (Hardin's "0..(h-1) arrays, each
  element the minimum of `g` adjacent elements", never filed at these parameters; no match
  2026-10-31).
- [ ] **Tower-spacing table comments**: one comment each on the tables A217839 / A217883 /
  A217954 / A228461 giving the castle reading and the running-minimum proof (A217839 is the
  row `h = 2`). The twenty matched cells, with `(h, g) = (2, 7)` = A217838, are covered by
  the tables, so no per-cell comments (`wiki/pages/tower-spacing-castles.md`).

### 4. Candidates (found on the wiki, not yet assessed)

Each gets a verdict: submit (move to stage 3) or skip (move to "Skipped", with the reason).
The no-match searches below whose terms are given here were run again on 2026-10-31, still
with no match.

- [ ] **Castles that never drop by two, by semi-perimeter** (moved from IDEAS.md): `1, 2, 5, 12, 29, 71, 175, 434, 1082, 2709, 6807, 17157, …`
  (columns never more than one lower than the column before, any ends) is absent from OEIS (searched 2026-09-27) and has two
  readings joined by a verified bijection: valleyless Motzkin meanders of length `s − 2`, which Prodinger prints as "not in" OEIS
  (`wiki/pages/motzkin-castles.md` §6-7). Draft package in `raw/oeis-pe502/`: terms to 30+, GF from the kernel solution, both
  readings, A004148 (the returning sub-count) as cross-reference. Strongest novel candidate of the Motzkin thread.
- [ ] **Tree castles by area, `h ≥ 8`** (moved from IDEAS.md): `wiki/pages/tree-castle-by-area.md` identifies `h = 5, 6, 7` as
  interlinks; `h = 8` has no match (searched 2026-09-26) and is a new-sequence candidate with the GF
  `(1 + P_h(q))/(1 − q − q·P_h(q))`, `P_h(q) = q² + ⋯ + q^h`.
- [ ] **New-sequence candidates**, each only if it brings its own formula
  (the *Search record* at the end of this file, "Other rows"):
  - **The `F(w,h)` array:** rows `F(w,4)`, `F(w,5)`, `F(w,6)`; the odd-block rows
    `odd(w,3)`, `odd(w,4)` and `odd(w,h≥3)` generally; the column `F(4,h)` (`0, 10, 21,
    117, 122, 448, …`); further rows and columns. Searched rows and columns: no match
    2026-10-04. The `w = 3` column facts are under stage 3.
  - **Area:** the parity-refined area sequences (`cev+cod = A001523`), `strict_vee`.
  - **Towers and signed counts:** tower rows `w ≥ 6` (`w = 6, 7`: no match 2026-10-04); the
    `P(k,·)` families for `k ≥ 2`; `|P(k,5)|`, `|P(k,6)|`, the `k`-direction rows (no match
    2026-10-04).
  - **Fibonacci sub-families:** the `(1,7)`, `(2,7)`, `(2,10)`-RLL Fibonacci castle counts;
    the Jacobi-Perron denominators of `2ψ²` (no match 2026-10-04).
  - **Pell, 1-smooth and m-smooth** (`wiki/pages/1-smooth-castles.md`,
    `wiki/pages/m-smooth-castles.md`):
    - the Pell castle rows (even-block, odd-block, signed; no match 2026-10-04), which are
      column 2 of the A283595 parity triangles below;
    - column 3 of A283595, the 1-smooth castles of exact height 4 with first column at
      height 1: `1, 5, 19, 64, 202, 612, …` from width 4, `= F_{2w−1} − P⋆_w`, g.f.
      `x⁴/((1−3x+x²)(1−2x−x²))`; no standalone match 2026-10-06. If A283595 gets its
      column g.f., a column entry may be redundant;
    - the PE 502 parity split of A283595 as two triangles (even-block, odd-block); no match
      2026-10-06; messy recurrences (order 11 at height 4);
    - the free-first-column 1-smooth castles of exact height 4: `1, 3, 9, 27, 79, 227, 643, …`;
      no match 2026-10-06;
    - the m-smooth diagonal castles `h = m + 2`, g.f.
      `m x³/((1−(m+1)x−m x²)(1−(m+1)x))` (`m = 1` gives `A094706(w − 2)`): the `m = 2` row
      `2, 12, 58, 252, 1034, …` from width 3 has no match (2026-10-06); `m = 3, 4` not
      searched;
    - the 2-smooth triangle by `(w, h)` (`1; 1, 1, 1; 1, 3, 5, 2, 1; 1, 7, 19, 12, 8, 3, 1;
      …`); no match 2026-10-06.
- [ ] **A014105** (second hexagonal numbers `n(2n+1)`): the odd half of the `F(3,h)` column,
  `F(3, 2m+1) = A014105(m)` (verified `m ≤ 11`, 2026-10-04), now also stated under the
  stage-3 `w = 3` column item. Open question: a separate comment on this dense entry, or
  only the column entry.
- [ ] **A004148** (generalized Catalan numbers; peakless Motzkin paths, RNA secondary
  structures): castle comment, the castles that drop by at most 1 and end at height 1, by
  semi-perimeter `s`, number `A004148(s − 1)` (`1, 1, 2, 4, 8, 17, 37, 82, 185, 423, 978`
  from `s = 2`; matched over 21 terms, 2026-09-26). Their mirror images are the bargraphs
  with no double rise, which Deutsch and Elizalde map bijectively to RNA secondary
  structures. Open question: whether the entry already carries the Deutsch-Elizalde
  bargraph reading, which would make the castle comment a restatement
  (`wiki/pages/motzkin-castles.md`,
  `wiki/pages/deutsch-elizalde-2016-bargraphs-cornerless-motzkin.md`).

- [ ] **A372325 comment** (`wiki/pages/von-neumann-castles.md`): A372325, "Numbers whose binary
  expansion has an even number of 1's among positions listed in this sequence" (David A. Madore), is the
  set of `m` for which A116549(`m`) is odd, the hereditarily finite sets of Ackermann code `m` with an odd
  number of pairs of braces, and so the `m` whose castle `ack(m)` has an odd number of blocks: A116549
  satisfies `a(m) = 1 + Σ a(k)` over the binary 1s `k` of `m`, so `a(m)` is odd exactly when an even
  number of those `k` have `a(k)` odd, which is the entry's rule. Equal for `m < 2^16` and on the 63-term
  data field (2026-10-28). The entry cross-references only A133457 and A272011. A comment plus the
  reverse link on A116549; the complement, `1, 3, 4, 6, 9, 11, 12, 14, …` (A116549 even), has no match
  (*Search record*).
- [ ] **A388547 castle comment** (`wiki/pages/golden-silver-bronze-plastic-castles.md`,
  `wiki/pages/semi-perimeter-growth-census.md`): for `k ≥ 2`, `T(n, k)` is the number of
  castles of height `k` whose columns all have height 1 or `k`, with semi-perimeter `n + 1`
  (width plus blocks): delete the bottom row and lengthen each run of height-`k` columns by
  `k − 1`. Column 2, `A077855(n − 2)`, is then all castles of height 2 by semi-perimeter, and
  columns 3 and 4 are A130578 and A209231. None of the four entries states a castle reading
  (read 2026-10-26). Checked against enumeration for every row `n ≤ 12` of the data. One
  comment on the table, as for the tower-spacing tables.

- [ ] **Mersenne castles** (`wiki/pages/mersenne-castles.md`): castles whose neighboring
  heights are in ratio 1, 2, 3/2 or 4/3, or the inverse. The count at height `h` equals the
  count at `h₀`, the largest divisor of `h` of the form `2^a 3^b`, so the family is the rows
  `h₀ = 4, 6, 8, 9, 12, …` (heights 2 and 3 are A000225 and A106514). The row `h₀ = 4`,
  `1, 5, 21, 79, 281, 965, 3239, 10703, …`, brings its own g.f.
  `x(1 − x)/((1 − 2x − x²)(1 − 4x + 2x² + 2x³))` and grows at `3.17008…`, the largest root of
  `x³ − 4x² + 2x + 2`. No row, parity split, signed row or growth constant has a match
  (searched 2026-10-28; *Search record*). Open questions: one entry for the `h₀ = 4` row, or
  an array over `(w, h₀)` (the array over `(w, h)` repeats its rows); whether the rows
  `h₀ ≥ 6` have g.f.s short enough to state; and whether `ρ_cons(4)` is worth a constant entry.
- [ ] **A167606 castle comment** (`wiki/pages/totient-castles.md`): the compositions of `n`
  whose adjacent parts are relatively prime are the totient castles of area `n`, the castles
  whose neighboring columns have coprime heights (a castle of area `n` is a composition of
  `n`, its column heights in order). Matched against the b-file for `n ≤ 40` (2026-10-28).
  The entry has only Kotesovec's `a(n) ~ c·d^n`, `d = 1.87801…`, and no comments (read
  2026-10-28). The connection is on the wiki page, section *By area*, cited to the live
  entry, with the growth `d` reproduced to 13 digits at `n = 200`. The signed count by
  area, `Σ (−1)^blocks` = `−1, 0, 0, 1, −2, −3, −8, −6, −12, −6, −22, −20, −56, …` from
  `n = 1`, has no match (signed and negated, 2026-10-28).
- [ ] **The Euler product `Λ = 0.67846225243…` of the totient castles**
  (`wiki/pages/totient-castles.md`): `Λ = Π_p (1 − (1 − x_p)/p)`, with `x_p` the positive
  root of `x² + (p − 1)x − (p − 1)` (`x_2 = 1/φ`), and the largest eigenvalue of the
  coprimality matrix on `1, …, h` is `Λh + O(h^{1/2+ε})`, proved on the page. No match for
  the digits `6, 7, 8, 4, 6, 2, 2, 5, 2, 4, 3, 4` (2026-10-28). A decimal-expansion entry
  needs far more digits than the 11 on the page; after dividing by `6/π²` the factors are
  `1 + O(p^{−3})`, so the tail needs an acceleration (a prime zeta expansion) for 100 digits.
- [ ] **Totient castles and strips by width** (`wiki/pages/totient-castles.md`): the castles
  of height 3, `1, 4, 12, 33, 86, 218, 543, 1338, 3274, 7975` from `w = 1`, `= A001333(w + 1)
  − F_{w+2}` (proved); the castles of heights 4, 5 and 6 (`1, 4, 16, 55, 184, 590, …`,
  `1, 8, 42, 197, 866, 3670, …`, `1, 4, 24, 115, 564, 2634, …`); the even-block castles of
  heights 3 and 4; and the strips, words over `{1, …, h}` with coprime neighboring letters,
  `4, 11, 33, 96, 283, 829, …` at `h = 4`, `5, 19, 75, 293, 1149, …` at `h = 5`,
  `6, 23, 99, 408, 1713, …` at `h = 6`, `7, 35, 187, 977, 5149, …` at `h = 7`. No match for
  any (2026-10-28). The natural entry is the square array of strips by `(h, w)`, whose row
  `h` has the characteristic polynomial of the coprimality matrix as denominator; rows 2 and
  3 are `F_{w+2}` and A001333(`w + 1`).
- [ ] **Open-stroke castles** (`wiki/pages/konigsberg-castles.md`): the castles whose graph,
  with one ground vertex joined to the bottom row, has exactly two odd vertices. By height
  `h = 1…12`: `3, 33, 137, 377, 831, 1593, 2773, 4497, 6907, 10161, 14433, 19913`; at even
  widths `1, 25, 121, 351, 793, 1541, …`; even-block `0, 23, 49, 225, 354, 887, …`;
  odd-block `3, 10, 88, 152, 477, 706, …`; by width, the finite rows `1, 3, 3, 6, 3, 10, 1,
  5, 0, 1` at height 2 and `1, 2, 1, 12, 5, 22, 5, 35, 3, 29, 1, 15, 0, 5, 0, 1` at height
  3. No match for any (2026-10-28). The totals follow `(2h⁴ + 11h³ − 5h² − 2h + 3)/3` for
  `h ≤ 12` by computation only: the odd-width part, `h² + 3h − 2`, is proved, the even-width
  part is not (the open S Division item of IDEAS.md). Wait for that proof before a draft.
- [ ] **The Hilbert word array** (new square array; `wiki/pages/hilbert-castles.md`): `A(n, k)`,
  the number of words of length `n` over a `k`-letter alphabet in which no two neighboring
  letters are neighbors in the alphabet, read by antidiagonals as A220062 is (`1, 1, 0, 1, 1, 0,
  1, 2, 1, 0, 1, 3, 2, 1, 0, 1, 4, 5, 2, 1, 0, 1, 5, 10, 9, 2, 1, 0, …`); no match in either
  reading order (2026-10-28). Its columns `k = 1, …, 11` are A000012, A040000, A083318, A126358
  and David Nacin's A287804, A287806, A287808, A287812, A287816, A287825, A287832, which
  cross-reference each other, but no array collects them and none cites A220062, the array of
  the complementary rule ("neighboring letters are neighbors in the alphabet"). Its own formula: column `k` has g.f.
  `1/Sum_{n>=0} A220062(n, k)(-x)^n`, the Carlitz-Scoville-Vaughan theorem for a relation and its
  complement (`wiki/pages/gessel-2013-carlitz-scoville-vaughan.md`); checked on every
  antidiagonal of the A220062 data, columns `k ≤ 8` (`bin/python/hilbert_castles.py` item [9]).
  The alternative to a new array is the same formula as one line on each Nacin entry.
- [ ] **Hilbert castles of height 4** (`wiki/pages/hilbert-castles.md`): `1, 5, 17, 51, 145, 401,
  1091, 2937, 7849, 20867, …` from `n = 1`, the quaternary sequences of length `n` that contain
  the largest digit and in which no two consecutive terms have distance 1:
  `A126358(n) − A083318(n) = 2F(2n+1) − 2^n − 1`, g.f.
  `x(1 − x − x²)/((1 − x)(1 − 2x)(1 − 3x + x²))`; no match 2026-10-28. The path on four
  vertices is its own complement, so the same numbers count the base-4 words with adjacent
  digits differing by at most 1 that contain the digit 2 (checked for `n ≤ 8`). Heights 5 to 7,
  the even/odd splits and the castle array have no match either (*Search record*), but bring no
  formula beyond differences of `1/Z_h(−x)`.
- [ ] **A019274 word comment** (`wiki/pages/castle-classification-shape.md`, paragraph
  *m-disparate castles*): for `n ≥ 4` and every `m ≥ 2`, `a(n)` is the number of words of length
  `n − 2` over `{1, …, m + 2}` in which neighboring letters differ by at least `m` and the letter
  `m + 2` occurs, the m-disparate castles of height `m + 2`. Proof: the allowed pairs form the
  path `(m + 1) − 1 − (m + 2) − 2` (the other letters have no neighbors), which has `2F(n)` walks
  with `n − 2 ≥ 2` vertices, and the two walks on the edge `1 − (m + 1)` avoid `m + 2`. The entry
  states no word or walk reading (read 2026-10-28: recursive calls, signed Fibonacci
  representations, pedigrees). Checked for `m ≤ 9`, `n ≤ 32`, and on all 37 terms as `2F(n) − 2`.
- [ ] **m-disparate castles of height `m + 3`, `m ≥ 3`**: `1, 6, 18, 46, 114, 272, 638, 1476,
  3386, 7720, …` from `w = 1`, `2(A006356(w) − F(w + 2))` for `w ≥ 2`. For `m ≥ 3` the allowed
  pairs on `m + 3` heights are always the same six, `1−(m+1)`, `1−(m+2)`, `1−(m+3)`, `2−(m+2)`,
  `2−(m+3)`, `3−(m+3)`, so for `w ≥ 2` the strips number `A052994(w + 2) = 2·A006356(w)` at every
  `m ≥ 3`, and the castles subtract the `2F(w + 2)` strips on `m + 2` heights. No match
  2026-10-28. Checked for `m = 3, …, 9`, `w ≤ 25` (`bin/python/hilbert_castles.py` item [9]); the
  catalog row (`disparate-5`, height 6 at `m = 3`) has the terms but not this formula.

- [ ] **A393774 triangle-stack comment** (`wiki/pages/keystone-castles.md`): `a(n − 1)` is the number
  of keystone castles with `n` cells, the stacks of unit triangles on a full bottom row of `k` up-triangles
  and the `k − 1` down-triangles between them, every higher up-triangle resting on a down-triangle and
  every down-triangle held by the two up-triangles beside it; equivalently the triangle stacks of A224704
  whose boundary small Schröder path meets the x-axis only at its two ends. The boundary of such a stack
  is `U P D` with `P` a large Schröder path, and the area under `U P D` is `q` times the entry's
  continued fraction (a flat step at level `j` weighs `q^{2j+2}`, a rise from level `j − 1` to `j` with
  its fall `q^{2j+1}`). So `A224704(q) = 1/(1 − q·A(q))`, `A(q)` the g.f. of this entry, the inner fraction
  of Bala's continued fraction on A224704. The entry has no comment and no cross-reference to A224704
  (read 2026-10-29: name, b-file, Cf. A088352, A316585). Checked: the keystone castles by cells against
  the b-file for `n ≤ 80`, and `1/(1 − q·A(q))` against the A224704 b-file for `n ≤ 80`. Two formula lines
  for the same edit, from Bala's ratio `N/D` of q-series for A224704 (`N(q) = Σ (−1)^n q^{2n²+n}/((1 − q²)⋯(1 −
  q^{2n}))²`, `D(q)` the same with `q^{2n²−n}`): `G.f.: (1 − D(q)/N(q))/q`, and `a(n) ~ c·r^n` with
  `r = 1/y_0 = 1.46274945341084066709…`, `y_0 = 0.68364407702781838698…` the smallest positive zero of `N`, and
  `c = D(y_0)/(y_0² N'(y_0)) = 0.22983073631120755325…`; `a(n)·y_0^n` agrees with `c` to 20 digits at
  `n = 200` (2026-10-30; `wiki/pages/keystone-castles.md`, *Triangle stacks are rows of keystone castles*).
  - [ ] **The A393774 constants** (after the A393774 edit, as A347901 and A379091 are to A005169): the
    decimal expansions of `y_0 = 0.68364407702781838698…` and `1/y_0 = 1.46274945341084066709…`, no match
    for either (2026-10-30).
  - [ ] **A224704 back-link** (after the A393774 edit): Cf. A393774, and a formula line `G.f.: 1/(1 -
    x*B(x)) where B(x) is the g.f. of A393774`; the stacks with a full bottom row are the pieces of
    which every stack is a sequence, side by side.
- [ ] **Lehmer's Salem number of degree 6** (new constant; `wiki/pages/keystone-castles.md`,
  `wiki/pages/area-growth-census.md`): `1.40126836793985491510…`, the largest root of
  `x⁶ − x⁴ − x³ − x² + 1`, the degree-6 number of Lehmer's 1933 table and the smallest of the 11 Salem
  numbers of degree 6 below 2 that the census search finds. The OEIS has no decimal expansion for it
  (searched 2026-10-30; it has the second smallest known Salem number and Lehmer's constant), and A143438
  expands `1/p(x)` for its polynomial. Two castle readings: the keystone castles of height 2 grow by cells
  at it, and it is the growth by area of square-grid strip rules from height 3.
- [ ] **A143438 Salem-polynomial comment** (low priority; `wiki/pages/keystone-castles.md`): the entry's
  Salem polynomial `p(x)` is the denominator of the keystone castles of height at most 2 by cells,
  `x(1 − x⁴)/p(x)`, and of those of height 2, `x⁴/((1 − x²) p(x))`, so the castles of height 2 with `n` cells
  number `Σ_{j ≥ 0} a(n − 4 − 2j)` (checked for `n ≤ 40`). The entry has only its recurrence, the g.f. and
  the Salem remark (read 2026-10-30).
- [ ] **A071688 fountain comment** (`wiki/pages/brick-wall-castles.md`): `a(n)` is also the number of
  fountains of coins with `n` coins in the bottom row whose rows have an even number of maximal runs of
  coins in all. The level of each up-step of a Dyck path of semilength `n` gives the slant heights of a
  fountain, and the fountain then has `n + 1 − p` runs for a path with `p` peaks; for odd `n` even runs
  are even peaks (Au's comment), and for even `n` both halves are `C_n/2`. The entry states plane trees and
  Dyck paths by peaks, with no fountain reading (read 2026-10-29). Checked for `n ≤ 16`. Low priority.
- [ ] **Keystone castles by height** (new triangle; `wiki/pages/keystone-castles.md`): `T(w, h)`, the
  keystone castles of width `w` and height `h`, which are the large Schröder paths of semilength `w − 1`
  and height `h − 1`: `1; 1, 1; 1, 4, 1; 1, 12, 8, 1; 1, 33, 43, 12, 1; 1, 88, 197, 91, 16, 1; …`. No
  match for the triangle, its reversed rows, or its columns `h = 3` (`1, 8, 43, 197, 833, 3367, 13244`) and
  `h = 4` (`1, 12, 91, 564, 3133, 16289`), and no OEIS name gives Schröder paths by height (2026-10-29).
  Column `h = 2` is A027941, `F(2w − 1) − 1`. Its formula: the Schröder paths of height at most `k` have
  g.f. `Sch_k = 1/(1 − x − x Sch_{k−1})`, `Sch_0 = 1/(1 − x)`, and column `h` is `x(Sch_{h−1} − Sch_{h−2})`, with `Sch_{−1} = 0`.

**Skipped (assessed, with reason):**

- A006318 / A088617 / A001006 / A027941 (the keystone castles by width, `A006318(w − 1)`, by blocks,
  `A088617(w − 1, b − 1)`, by width plus blocks, `A001006(s − 2)`, and of height 2, `A027941(w − 1)`):
  dense entries, and each count is a Schröder-path count the entry already states (Schröder paths, by
  up-steps; Motzkin paths, the Schröder path read with unit flat steps) through the boundary of the
  castle (`wiki/pages/keystone-castles.md`).
- A000108 / A080936 / A001263 / A004148 / A005169 (the brick-wall castles by width, height, blocks,
  semi-perimeter and cells): A005169 counts the fountains themselves, and the others are Dyck-path and
  Motzkin-path counts the entries state, through the slants of a fountain
  (`wiki/pages/brick-wall-castles.md`).
- A048004 / A000100 / A000102 / A006979 / A006980 (the castles of area `n` and exact height
  `h`, `T(n − 1, h − 1)`, and the columns `h = 3, …, 6`): every entry already counts the
  compositions of `n` by largest part, which are the castles by area (A048004:
  "Equivalently, number of compositions of n+1 having largest part (exactly) k+1"; A006980
  is the 6th column of A048004).
- A000225 / A002662 / A002664 / A001792 (the towers of height at most 1 with at least 1, 2
  and 3 blocks, and their total block count): dense binomial-sum entries, and A002664 and
  A001792 already state the run readings ("at least three runs of ones", "the number of runs
  of consecutive 1's in all binary sequences of length (n+1)"), which are the towers' block
  counts.

- A000129 / A001333 / A171842 (the Pell castle strip under its three boundary conditions):
  dense entries, and a strip need not reach its ceiling, so it is not a castle family; the
  castle readings go on A094706, A106514 and A283595 (the castles of exact height 3). A171842
  already has the equivalent "Motzkin n-paths of height <= 2" reading.
- A001519 / A057960 / A085810 (anchored 1-smooth strips with ceilings 4, 5, 6) and A007482 /
  A015530 / A015537 (anchored m-smooth strips on the diagonal `h = m + 2`, `m = 2, 3, 4`):
  strips, not castle families, for the same reason; A057960 and A085810 already carry the
  equivalent corridor-path reading, and A001519 is dense. The castle readings go on A283595
  and the diagonal castle rows.
- A000225 / A001047 / … (`h^w − (h−1)^w`, all castles of exact height `h`, one row per `h`):
  dense entries, and the array A047969 already has the reading (skipped below).
- A000071 (the Fibonacci castles of width `w`, `A000071(w+2)`; the castles of height 2 with
  area `A`, `A000071(A+1)`): the entry already has both, as "nonempty subsets of {1,2,...,n}
  that contain no consecutive elements" and Arndt's "compositions of n with maximal part 2".
- A047969 (castles of width `k+1` and height `n+1`, `h^w − (h−1)^w`): the entry already has
  Arnold's "a(n-1, k-1) is the number of ordered k-tuples of positive integers such that the
  largest of these integers is n", the column heights of those castles.
- The plastic strip (rule `1→3, 2→1, 3→{1,2}`): its count is `A000931(w + 9)`, Padovan,
  which the entry already covers with word and automaton readings (Finch's `(1,2)`-RLL
  words, Deutsch's compositions into 2s and 3s), and the rule is the wiki's own:
  `raw/oeis-pe502/xrefs/A000931-plastic-strip.md`.
- A000931 (maximal Fibonacci castles, `A000931(w + 6)`): the entry already counts the maximal
  independent sets of the path graph, which is the same statement.
- The signed convex castles (period 6) and the digits of `q_1` (no match): nothing to submit.
- A000930 (spaced castles, `A000930(w + 2) − 1`): the entry already has the "at least two
  zeros between successive ones" comment; A077868 is the better home.
- A003849 / A001950 / A003622 (the 56-column castle from the Fibonacci word): a single castle,
  not a sequence interpretation.
- A332578 (compositions whose negation is unimodal, the vee castles by area): the entry
  already defines them and links A001523; no castle statistic sets them apart (a vee castle
  has `c(1) + c(w) − min(c)` blocks), so a comment would rename the definition:
  `raw/oeis-pe502/xrefs/A332578-castle.md`.
- A003586 / A071521 (the heights `2^i 3^j ≤ h`, the class of height 1 under the consonance
  rule of the Mersenne castles, and their number): dense entries, and the class is the
  3-smooth numbers by definition, reached from 1 by octaves and fifths; A003586 already notes
  the music-theory history (de Vitry's harmonic numbers, the Pythagorean comma).

- A000009 / A067661 / A067659 / A010815 (the Euler castles by area, their even-block and
  odd-block counts, and the signed count, `wiki/pages/euler-castles.md`): A000009 already has
  Perry's "Number of partitions of n where if k is the largest part, all parts 1..k are
  present", which lists an Euler castle's column heights, with the Ferrers-dual proof; an
  Euler castle's blocks are the parts of its row partition, so A067661 and A067659 count the
  even-block and odd-block ones by their definitions; and A010815 is Euler's pentagonal
  theorem itself, with Franklin's involution as its classical proof.
- A000045 / A010892 (the Euler castles by semi-perimeter, `F_{s−1}`, and their signed count
  `−A010892(s − 2)`, period 6): dense and periodic entries; the count is the compositions
  `C(w − 1, h − 1)` summed along `w + h = s`.
- The Königsberg castles (the double staircases `(1, …, k, k, …, 1)`,
  `wiki/pages/konigsberg-castles.md`): one castle at each even width, not a sequence.

- A118649 / A052994 (the 2-disparate strips on five heights, `A118649(w + 1)`, and the
  m-disparate strips on `m + 3` heights for `m ≥ 3`, `A052994(w + 2) = 2·A006356(w)`, `w ≥ 1`,
  checked on 27 and 28 terms): strips, not castle families, as for A001519 above; the castle
  rows are the stage-4 items above.
- A083318 / A126358 / A287804 … A287832 (the Hilbert strips on `h = 3, …, 11` heights): David
  Nacin's comment on A083318 and A126358 and his names of the others already state the reading,
  words with no two consecutive terms at distance 1.

### Done (live on OEIS)

Checked live 2026-10-31, A005891 and A003410 on 2026-11-06, A226274 and A038505 on
2026-11-11, A097862 on 2026-11-18, and A094706, A271942 and A005408 on 2026-11-26: every edit
below is in place, and none of these entries has an open edit.

- [x] **A094706 → A283595, with two formula corrections and a Python program** (submitted
  2026-11-18, #62–#69, approved: A094706 #73, Nov 25 2026, Sean A. Irvine; Michel Marcus
  changed the Sergio Falcon link in #70 and reverted it in #71, so the entry is as submitted).
  Paul Barry's convolution sum had `(1+sqrt(2))^n - (1-sqrt(2))^n` where `^k` belongs (as
  written it is `Pell(n)*(2^(n+1)-1)`, so a(1) = 3), and Reinhard Zumkeller's line read
  `sum of n-th row in A101164 = A000129(n) - A000079(n)` (row `n` of A101164 sums to
  `a(n-1)`, and the right side gives a(0) = -1); both now read as corrected, each marked
  "[Corrected by _Chaz Reid_, Nov 18 2026]", and match the 1001 b-file terms. The formula
  `a(n) = A283595(n+1, 2) for n >= 1.`, a Python program of R. J. Mathar's
  `A000129(n+2) - 2^(n+1)` (checked to `n = 1000`), and A283595 appended to the Cf. line,
  `Cf. A000079, A000129 (Pell numbers), A101164, A255494, A283595.`:
  `raw/oeis-pe502/xrefs/A094706-A283595.md` (A283595's `Column k=2 gives A094706(n-1).`;
  checked by `bin/python/a283595_column_gf.py`).
- [x] **A271942 → A001263, with the A145904 and A273350 connections** (submitted 2026-11-19,
  #36–#37, approved: A271942 #38, Nov 25 2026, Sean A. Irvine, with no editor changes), the
  reverse link for the approved A001263 edit (#792). One comment, signed Nov 19 2026, after
  "Connection with A145904 should be explored.": column `k` is row `k-1` of A145904, the
  Hilbert transform of A001263, by A001263's formula
  `T(m+k,k) = Sum_{j=1..k} A001263(k,j)*binomial(m+k-j-1,k-1)`, so the rows read backwards are
  the antidiagonals of A145904; and since a bargraph's semiperimeter is its width plus its up
  steps, `T(n,k) = A273350(n,n-k)`, so A145904 and A273350 are the same array, as conjectured
  on both. The formula `T(n,k) = A273350(n,n-k).`; `Columns k=2..5 give A005408(n-3),
  A005891(n-4), A063490(n-4), A160747(n-6).`; and
  `Cf. A001263, A082582, A145904, A271943, A273350.`:
  `raw/oeis-pe502/xrefs/A271942-A001263.md` (checked against the A271942 b-file by
  `bin/python/tower_t_cores.py` and the draft's script).
- [x] **A005408 3-cores by corners** (submitted 2026-11-19, #520–#526, approved: A005408 #527,
  Nov 25 2026, Sean A. Irvine). One comment, signed Nov 19 2026, `a(n)` = 3-core partitions
  with `n` corners (Cho et al., Proposition 3.4, p. 14 "cc(3, m) = 2m + 1"); the Cho et al.
  link, after Hongwei Chen; and the t-core family Cf. line, which A005891, A063490 and A160747
  already carry with A005408 as `t = 3`. In review, Michel Marcus (Nov 19) pointed out the
  typo "hte" in the comment, which Chaz Reid fixed (#523), along with a space at the start of
  the link text (#525); Michel Marcus (#522) changed the Somos link to its web.archive.org
  copy and the two Stein links to https: `raw/oeis-pe502/xrefs/A005408-tower.md` (checked by
  `bin/python/tower_t_cores.py`).

- [x] **A097862 castles, columns 1 and 2, Dyck paths by height, trinomial form and the link
  back to A283595** (submitted 2026-11-11, #43–#46, approved: A097862 #47, Nov 17 2026, Sean
  A. Irvine, with no editor changes). One comment, `T(n,k)` = castle polyominoes of width
  `n+1` and height `k+1` whose first and last columns have height 1 and whose neighboring
  columns differ in height by at most 1, and the PE 502 link. One formula block, signed Nov 11
  2026: the binomial sum over A080936, the trinomial form for `k >= 1` and `n <= 4*k+1` (Chaz
  Reid dropped the bound `2*k <= n` in #45), and `T(n,2)` as the running sums of A094706.
  `Cf. A001006, A027907, A080936, A094706, A283595, A333498.` and
  `Column k=1 gives A000225(n-1).`: `raw/oeis-pe502/xrefs/A097862-A283595.md`
  (`wiki/pages/1-smooth-castles.md`).

- [x] **A226274 → A226136** (submitted 2026-11-03, #21–#23, approved: A226274 #26, Nov 10
  2026, Sean A. Irvine), the link back for the approved A226136 edit (#29): the formula
  `a(n) = A226136(3*n-1) - 1.` and A226136 appended to the Cf. line, `Cf. A226271, A226275,
  A226080, A226081, A226130, A226136.`, both as submitted:
  `raw/oeis-pe502/xrefs/A226274-A226136.md` (`wiki/pages/fibonacci-castles-sub-families.md`).
- [x] **A038505 → A146559** (submitted 2026-11-04, #141–#142, approved: A038505 #143, Nov 10
  2026, Sean A. Irvine, with no editor changes), the link back for the approved A146559
  comment: A146559 appended to the Cf. line, `Cf. A000225, A000749, A009116, A009545,
  A038503, A038504, A146559.`: `raw/oeis-pe502/xrefs/A038505-A146559.md`.

- [x] **A003410 → A226136** (submitted 2026-11-01, approved: A003410 #76, Nov 02 2026,
  Michael De Vlieger, reviewed by Joerg Arndt, #75), the link back for the approved A226136
  edit (#29): the formula `a(n) = A226136(n) for n >= 4. - _Chaz Reid_, Nov 01 2026` and
  A226136 in Emeric Deutsch's Cf. line, `Cf. A171855, A226136.`, unsigned. In review, Andrew
  Howroyd (#72–#74, Nov 01) wrote the name as "Expansion of g.f. (1 + x)*(1 + x^2)/(1 - x -
  x^3)." and moved the signed `Cf. A226136` line into Emeric Deutsch's line:
  `raw/oeis-pe502/xrefs/A226136-A003410.md` §"Edit 2"
  (`wiki/pages/fibonacci-castles-sub-families.md`).
- [x] **A005891 castles of width 3 and 4-cores** (submitted 2026-10-21, approved: A005891
  #152, Nov 01 2026, Sean A. Irvine, with no editor changes), the A160747 form at `t = 4`:
  `a(n)` = 4-cores with `n` corners = castles of width 3 with `n + 1` blocks. Formula block:
  Cho et al.'s Prop. 3.4 sum and `a(n) = A271942(n+4, 3)`; the Narayana row-3 line was cut in
  #140, Oct 21, since the entry's "triangular numbers convolved with [1, 3, 1, 0, 0, 0, ...]"
  comment (Adamson and Povolotsky, May 29 2009) already states it. Links to Cho et al. and
  PE 502; `A001263, A271942` added to the first Cf. line, and the t-core family line. In
  review, Alper Ferudun (#142, Oct 21) added "without the rule that the number of blocks is
  even" to the castle comment and checked the counts and formulas; Michel Marcus (#144–#145,
  Oct 22) changed the Reiter link to https; Chaz Reid (#146–#147, Oct 22) changed "castles"
  to "castle polyominoes"; Michel Marcus (#148–#149, Oct 23) edited the Mathematica section;
  Jason Yuen (#150–#151, Oct 25) extended the Maple and Mathematica ranges to 50:
  `raw/oeis-pe502/xrefs/A005891-tower.md`, checked by `bin/python/tower_t_cores.py`.
- [x] **A001263 castles of width `n` with `m` blocks** (submitted 2026-10-23, approved: A001263
  #792, Oct 31 2026, Sean A. Irvine, with no editor changes). One comment block:
  `Sum_{k=1..n} T(n,k)*binomial(m+n-k-1, n-1)` = castle polyominoes of width `n` with `m`
  blocks, of any height and without the even-blocks rule, with the column-height definition
  and `See A005408, A005891, A063490, A160747 for n = 2..5`; a proof line from
  Deutsch-Elizalde eq. (2). The Deutsch-Elizalde and PE 502 links; a Python program for
  `T(n,k)`. Michel Marcus asked (Oct 23) why the castles of width `n` with `m` blocks are not
  submitted as a new array: they are A271942 (bargraphs by semiperimeter and width) at
  `(n + m, n)`, so Chaz Reid (#790–#791, Oct 23) added the formula
  `Sum_{k=1..n} T(n,k)*binomial(m+n-k-1, n-1) = A271942(n+m, n)` for `n, m >= 1` and
  `Cf. A005408, A005891, A063490, A160747, A271942.`:
  `raw/oeis-pe502/xrefs/A001263-tower.md` (`wiki/pages/tower-heap.md`),
  checked by `bin/python/tower_t_cores.py`.
- [x] **A283595 column g.f.** (submitted 2026-10-23, approved: A283595 #45, Oct 31 2026, Sean
  A. Irvine). One formula block: the g.f. of column `k` is `z^k/(R(k)*R(k+1))` with
  `R(2*j) = P(j) − z*P(j−1)`, `R(2*j+1) = P(j+1) − z^2*P(j−1)` (`P(k)` of A097862), and the
  product form `R(k) = Product_{i=1..k, i odd} (1 − (1 + 2*cos(i*Pi/(k+1)))*z)`, without the
  proof line; the editor wrote the subscripts as arguments, `R_k` to `R(k)` (#44).
  `Column k=2 gives A094706(n-1).` and a Python program:
  `raw/oeis-pe502/xrefs/A283595-column-gf.md`, checked by `bin/python/a283595_column_gf.py`
  (`wiki/pages/1-smooth-castles.md` §3.2-3.3).
- [x] **A160747 castles of width 5 and 6-cores** (submitted 2026-10-16, approved: A160747 #62,
  Oct 22 2026, Sean A. Irvine). Comment block: 6-cores with `n` corners = castle polyominoes of
  width 5 with `n + 1` blocks (column heights `c(i) >= 1`, fixed Oct 18 after Alper Ferudun's
  note), with the 6-abacus bijection of Cho et al. Formula block:
  `Sum_{k=1..5} A001263(5,k)*binomial(n+5-k, 4)`, Cho et al.'s Prop. 3.4 sum,
  `a(n) = A271942(n+6, 5)`; the editor removed the words after the formulas, including the
  "row 5 of A001263" clause. The PE 502 link (placed after Haws, before the Index link, at
  Stefano Spezia's request), `Cf. A001263, A271942` and the t-core family line:
  `raw/oeis-pe502/xrefs/A160747-tower.md` (`wiki/pages/tower-heap.md`).
- [x] **A063490 castles of width 4 and 5-cores** (submitted 2026-10-16, approved: A063490 #66,
  Oct 22 2026, Sean A. Irvine). Comment block: 5-cores with `n − 1` corners = castle polyominoes
  of width 4 with `n` blocks, with the 5-abacus bijection; Jason Yuen tidied the comment block
  and moved the PE 502 reference from REFERENCES to LINKS (Oct 18). Formula block:
  `Sum_{k=1..4} A001263(4,k)*binomial(n+3-k, 3)`, Cho et al.'s Prop. 3.4 sum,
  `a(n) = A271942(n+4, 4)`; the editor removed the words after the formulas, including the
  "x times row 4 of A001263" clause. `Cf. A001263, A064788, A185505, A271942.` and the t-core
  family line: `raw/oeis-pe502/xrefs/A063490-tower.md`.
- [x] **A038505 / A038503 / A146559** — the height-2 hyperbolic interlink
  (`raw/oeis-pe502/oeis-xref-draft.md`; `wiki/pages/hyperbolic-sequence-family.md`).
  Approved and live (checked 2026-10-04: A038503 #93, Oct 03 2026; A038505 #140, Oct 04 2026;
  A146559 #152, Sep 28 2026): castle comments, the A000225 decomposition formulas,
  `A146559 = A038503 − A038505`, `Cf. A000225` on both, the PE 502 link on A038505.
- [x] A038505 typo fix, "Project 502" → "Problem 502" (A038505 #140, Oct 04 2026).
- [x] **A038503 exact-height correction** (submitted 2026-10-04, approved: A038503 #99,
  Oct 04 2026, Michael De Vlieger). The "height at most 2" comment, which counted the
  `r = 0` term `C(n,0)` as a castle, is replaced by `a(n) − 1` = odd-block castles of width
  `n−1` and height 2:
  `raw/oeis-pe502/xrefs/A038503-exact-height.md`.
- [x] **A146559 castle comment** `a(n) = P(1, n−1)` (signed tower count at `k = 1`),
  submitted 2026-10-04, approved (A146559 #167, Oct 11 2026). Comment only, exact height:
  `a(n) − 1` = odd − even castles of height 2: `raw/oeis-pe502/xrefs/A146559-signed.md`
  (`wiki/pages/castle-sequence-catalog.md`, `wiki/pages/signed-tower-count.md`).
- [x] **A009545 castle comment** (submitted 2026-10-06, approved: A009545 #203, Oct 14 2026).
  Comment only, width `n`, no `− 1`: `a(n)` = even-block − odd-block castles of width `n` and
  height 2 whose last column reaches height 2, for `n >= 1`, then a sentence defining the
  castle, and the PE 502 link: `raw/oeis-pe502/xrefs/A009545-signed.md`
  (`wiki/pages/signed-tower-count.md`, `wiki/pages/tower-parity-sectors.md`).
- [x] **A226275 recurrence** (submitted 2026-10-11, approved: A226275 #26, Oct 15 2026). Link
  to the A226136 proof (Theorem 1(b)); one "From _Chaz Reid_, Oct 11 2026" block with "Above
  formula proven in Reid link", `a(n) = a(n-1) + a(n-3)` for `n >= 6` and
  `a(n) = A226136(n+2) − A226136(n+1)`; a Python program.
- [x] **A226136 → A003410** (submitted 2026-10-06, major edit 2026-10-11, approved: A226136
  #29, Oct 18 2026). Link to the proof PDF `a226136.pdf` "Proof of Barker's Conjecture for
  A226136"; one "From _Chaz Reid_, Oct 11 2026: (Start) … (End)" block with "Conjectures
  confirmed (see Reid link)", `a(n) = A003410(n)` for `n >= 4` (A003410's g.f. minus
  `1 + x + x^2 + x^3`) and `a(n) = 1 + Sum_{k=0..n-2} A226275(k)`; b-file `n = 1..1000`
  (terms 1..35 from Kimberling); the Kimberling–Moses Fibonacci Quarterly 52 (2014) link
  (Example 4.2); the linear-recurrence index entry, signature `(1,0,1)`; a Python program;
  `Cf. A003410` and `Cf. A226274, A226275`. Jason Yuen's 2026-10-13 edit extended DATA to 42
  terms and added keyword `easy`; the stray `a226136.txt` is deleted:
  `raw/oeis-pe502/xrefs/A226136-A003410.md`
  (`wiki/pages/fibonacci-castles-sub-families.md`).

## Ingestion queue (wiki pages not yet ingested)

- [x] **Dyck Words** — done (`wiki/pages/dyck-words.md`). The first-return grammar the
  castle U/R/D grammar generalizes; steep Dyck words → Motzkin (verified).
- [x] **Lattice Paths** — done (`wiki/pages/lattice-paths.md`). Origin of the U/R/D
  encoding; stars-and-bars `C(W+H,H)`.
- [x] **AOCP/Combinatorics** — done (`wiki/pages/aocp-combinatorics.md`). Knuth's
  inversions + the q-factorial generating function `∏(1−z^k)/(1−z)^n`; seeds
  `wiki/pages/permutation-inversions.md`, a concrete foundation for the q-equivalent thread.
- [x] **AOCP/Permutations** — done (`wiki/pages/aocp-permutations.md`). TAOCP Vol. 1
  basics: n!, the insert-into-slots construction (stars-and-bars root), Stirling &
  Legendre (verified).
- [x] **AOCP/Generating Functions** — done (`wiki/pages/aocp-generating-functions.md`).
  The Fibonacci method, linear-recurrence ⇒ rational GF, the operation algebra, and the
  negative binomial — the methodological bedrock of the castle's rational GFs.
- [x] **AOCP/Generating Permutations and Tuples** — done
  (`wiki/pages/aocp-generating-permutations-tuples.md`). Mixed-radix add-one (Algorithm M =
  the castle brute-force) and reflected Gray code; seeds the "generation algorithms in
  castle space" seminar thread above.
- [x] **AOCP/Binomial Coefficients** — done (`wiki/pages/aocp-binomial-coefficients.md`).
  Vandermonde's convolution (closes the convex-castle count), hockey-stick, negate-upper-index,
  2^n / alternating sum, Stirling numbers.
- [x] **AOCP/Multisets** — done (`wiki/pages/aocp-multisets.md`). Multinomial permutations,
  two-line arrays, Foata intercalation, and the unique cycle factorization that grounds the
  castle's permutation-cycle analogy.
- [x] **AOCP/Multinomial Coefficients** — done (`wiki/pages/aocp-multinomial-coefficients.md`).
  The multinomial coefficient, the multinomial theorem, and the telescoping-into-binomials
  factorization (the higher-D lattice-path count). Completes the AOCP web the castle references.
- [x] The general **Generating Functions** topic page (distinct from
  AOCP/Generating Functions) — the concept page `wiki/pages/generating-functions.md` is
  seeded; this standalone source is still queued.
- [x] **Dyck Words/Examples** — worked enumeration examples (by hand, Python, SymPy) for
  Dyck and steep Dyck words; referenced by Castle Factoring. Newly surfaced.
- [x] **Dyck Words/Lisp** — Dyck words as Lisp S-expression skeletons. Newly surfaced.
- [x] **AOCP/Multisets** — referenced by AOCP/Combinatorics and Lattice Paths; the
  multiset-permutation / multichoose machinery. Newly surfaced.
- [x] **Generating Functions** (general topic page) — done
  (`wiki/pages/generating-functions-topic.md`). Sedgewick–Flajolet/Trotter reference with
  an explicit PE 502 application; the imaginary-roots / EGF-parity / every-4th-term examples
  are the same operations the castle uses.
- [x] **Combinatorics** — the general umbrella topic page (distinct from AOCP/Combinatorics).

## Housekeeping

- [x] Setup note / README for collaborators — done (`README.md`): what the wiki is, its
  layout and conventions, and the fresh-clone setup (re-run `git config core.hooksPath
  bin/hooks`, MCP config paths are machine-specific, `assets/` PDFs are git-ignored and
  re-fetchable from charlesreid1.com).
- [x] Remote for backup/sharing — done. `origin` → github.com/eeggwall/castles-wiki
  (SSH); `main` tracks `origin/main`.

---

## Search record (statuses of the castle sequences on the wiki)

The OEIS status of each castle sequence on `wiki/pages/castle-sequence-catalog.md`, as last recorded: searches with no match (with their dates), near-misses, unsearched rows, and the entries that equal a castle count without stating the castle reading. The catalog section is given for each row; its terms and formulas are on the catalog page.

### Searched with no match, near-misses, unsearched

| catalog section | object | first terms | status as recorded |
|---|---|---|---|
| Tower-spacing skylines | `(h=5, g=4)` | `5, 25, 95, 295, 791, 1927, 4496, 10606` | **novel-candidate** (no match, 2026-10-16; order 17) |
| Tower-spacing skylines | `(h=5, g=5)` | `5, 25, 95, 295, 791, 1897, 4196, 8848` | **novel-candidate** (no match, 2026-10-16; order 21) |
| Tower-spacing skylines | `(h=5, g=6)` | `5, 25, 95, 295, 791, 1897, 4166, 8548` | **novel-candidate** (no match, 2026-10-16; order 25) |
| Tower-spacing skylines | `(h=6, g=4)` | `6, 36, 161, 581, 1792, 4955, 12889, 33279` | **novel-candidate** (no match, 2026-10-16; order 21) |
| Tower-spacing skylines | `(h=6, g=5)` | `6, 36, 161, 581, 1792, 4900, 12229, 28681` | **novel-candidate** (no match, 2026-10-16; order 26) |
| Tower-spacing skylines | `(h=6, g=6)` | `6, 36, 161, 581, 1792, 4900, 12174, 28021` | **novel-candidate** (no match, 2026-10-16; order 31) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | **Pell castles**: first column at height 1, height 3 | `0, 0, 1, 4, 13, 38, 105, 280, 729` | **interlink** → [A094706](https://oeis.org/A094706) (`= A094706(w−2) = P⋆_w − 2^{w−1}`, g.f. `x³/((1−2x−x²)(1−2x))`, proved; the entry has no castle reading, 2026-10-16) and column 2 of [A283595](https://oeis.org/A283595) (Motzkin prefixes by height, row `w − 1`); [[pell-castle](pages/pell-castle.md)] |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | both end columns at height 1, height 3 | `0, 0, 0, 0, 1, 5, 18, 56, 161, 441` | **interlink** → column 2 of [A097862](https://oeis.org/A097862) (Motzkin paths by height, row `w − 1`; g.f. `x⁵/((1−x)(1−2x)(1−2x−x²))`, the partial sums of the Pell castles shifted by 2; no match as a sequence of its own, 2026-10-16) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | even-block / odd-block Pell castles | `0, 0, 0, 0, 2, 13, 51, 154, …` / `0, 0, 1, 4, 11, 25, 54, 126, …` | **novel-candidate** (order 8 each; no match, 2026-10-16), [[pell-castle](pages/pell-castle.md)] |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | signed Pell castles (even − odd) | `0, 0, −1, −4, −9, −12, −3, 28, 71, 72, …` | **novel-candidate** (denominator `(1−x)(1−2x+2x²)(1−2x+3x²)`; no match, 2026-10-16) |
| 1-smooth castles of height h | `smooth(w, h)`, first column at height 1, height `h` | `h = 4`: `0, 0, 0, 1, 5, 19, 64, 202, 612`; one row per `h` on the concept page | **interlink** → column `h − 1` of [A283595](https://oeis.org/A283595) (Motzkin prefixes by height, row `w − 1`; checked for `h ≤ 7`, `w ≤ 14`). As a sequence of its own, the row `h = 4` agrees with [A378383](https://oeis.org/A378383) for `w ≤ 10` and differs at `w = 11` (5205 against 5206), so it has no match (2026-10-16); the row `h = 2` is [A000225](https://oeis.org/A000225)(`w − 1`); the row `h = 6` agrees with [A122611](https://oeis.org/A122611), the expansion of `1/η_12`, for `w = 6, …, 11` and differs at `w = 12` (6038 against 6039), because the g.f. is `x^h/(η_{2h} + x^h)`; the rows `h = 5…12` have no match (2026-10-22) |
| 1-smooth castles of height h | `strips(w, h)`, `h = 7…12` | `h = 7`: `1, 2, 5, 13, 35, 96, 267, 749, 2113, 5982` | **novel-candidate** (no match for `h = 7…12`, 2026-10-22); each agrees with [A005773](https://oeis.org/A005773) exactly for `w ≤ h` |
| 1-smooth castles of height h | even-block / odd-block, `h = 4` | `1, 5, 16, 42, 106, 287, 843, 2535` / `0, 0, 3, 22, 96, 325, 960, 2670` (from `w = 4`) | **novel-candidate** (order 11 each; no match, 2026-10-16) |
| 1-smooth castles of height h | even-block / odd-block / signed, `h = 5…12` | on the concept page | **novel-candidate** (no match for any of the 24 rows, nor for `h = 3, 4`, 2026-10-22); orders and signed growth for every `h` on the concept page |
| 1-smooth castles of height h | any first column, height `h = 4…12` | `h = 4`: `1, 3, 9, 27, 79, 227, 643, 1801, 4999` | **interlink** → [A188866](https://oeis.org/A188866)`(h − 1, w) − A188866(h − 2, w)`, the difference of two rows of the smooth-word table; as sequences of their own no match for `h = 4…12` (2026-10-22) |
| 1-smooth castles of height h | last column within 1 of the first (cyclic), height `h` | `A002426(w)` for `w ≤ 2h − 1`; `h = 3` from `w = 6`: `135, 351, 899, 2275, 5703` | **interlink** → [A002426](https://oeis.org/A002426)(`w`) for `w ≤ 2h − 1` (central trinomial coefficients); the rows `h = 3, 4` have no match from `w = 2h` on (2026-10-22) |
| m-smooth castles of height h | castles, `m = 2`, height 4 | `0, 0, 2, 12, 58, 252, 1034, 4092, 15802` | **novel-candidate** (g.f. `2x³/((1−3x−2x²)(1−3x))`; no match, 2026-10-16) |
| m-smooth castles of height h | castles, `m = 2`, triangle by `(w, h)` | `1; 1, 1, 1; 1, 3, 5, 2, 1; 1, 7, 19, 12, 8, 3, 1; …` | **novel-candidate** (no match, 2026-10-16) |
| m-smooth castles of height h | strips, `m = 2`, `h = 5` | `1, 3, 12, 47, 185, 728, 2865, 11275` | **interlink** → [A088132](https://oeis.org/A088132)(`w − 1`) (g.f. `(1 − x)/(1 − 4x + x³)`; the entry has no walk reading, 2026-10-22) |
| m-smooth castles of height h | castles of height `h ≥ m + 2`, other rows; their parity splits; rows with free and pinned ends | on the concept page | **novel-candidate** (no match for the `m = 2` castle rows `h = 4…12`, the `m = 2` parity rows at `h = 4`, the `m = 2` free and pinned rows at `h = 4, 5`, and the first rows at `m = 3, 4`, 2026-10-22) |
| Motzkin castles | even-block Motzkin-path castles | `0, 0, 1, 3, 6, 10, 20, 56, 168, 456, 1137, 2827` | **interlink** → [A343386](https://oeis.org/A343386) (`= A343386(w−1)`, odd Motzkin paths; no castle reading, 2026-10-16) |
| Motzkin castles | drops of at most 1, any ends, by semi-perimeter | `1, 2, 5, 12, 29, 71, 175, 434, 1082, 2709, 6807, 17157` | **novel-candidate** (no match, 2026-10-16); in bijection with the valleyless Motzkin meanders of length `s − 2`, which [[prodinger-2025-cornerless-motzkin-bargraphs](pages/prodinger-2025-cornerless-motzkin-bargraphs.md)] reports as absent from the OEIS; refined by last-column height and spires on [[motzkin-castles](pages/motzkin-castles.md)] |
| Motzkin castles | 1-smooth, first column at height 1, by semi-perimeter | `1, 1, 2, 4, 8, 16, 33, 69, 145, 307, 655, 1405, 3027` | **novel-candidate** (no match, 2026-10-16) |
| Motzkin castles | 1-smooth, any ends, by semi-perimeter | `1, 2, 5, 11, 24, 52, 113, 246, 537, 1176, 2583, 5688` | **novel-candidate** (no match, 2026-10-16) |
| Mersenne castles | castles of height `h₀ = 4, 6, 8, 9, 12, 16, 18` (by `A_Mersenne(w, h) = A_Mersenne(w, h₀)` every height repeats the row of its `h₀`, and `h₀ = 1, 2, 3` give 1, A000225, A106514) | `h₀ = 4`: `1, 5, 21, 79, 281, 965, 3239, 10703, 34981, 113433` | **novel-candidate** (no match for any of the 7 rows, 2026-10-28); g.f. at `h₀ = 4` `x(1 − x)/((1 − 2x − x²)(1 − 4x + 2x² + 2x³))`, [[mersenne-castles](pages/mersenne-castles.md)] |
| Mersenne castles | even-block / odd-block, `h₀ = 3, 4, 6, 8, 9, 12, 16, 18` | `h₀ = 4`: `1, 5, 18, 56, 169, 523, 1671, 5421` / `0, 0, 3, 23, 112, 442, 1568, 5282` | **novel-candidate** (no match for any of the 16 rows, 2026-10-28); `h₀ = 3` is the parity split of the 1-smooth castles of height 3 with any first column |
| Mersenne castles | signed (even − odd), `h₀ = 3, 4, 6, 8, 9, 12, 16, 18` | `h₀ = 4`: `1, 5, 15, 33, 57, 81, 103, 139, 225, 377, 499, 303, −599` | **novel-candidate** (signed values for all 8 rows, absolute values for `h₀ = 3, 4, 9`, no match, 2026-10-28) |
| Mersenne castles | the array `A_Mersenne(w, h)` read by antidiagonals `w + h` | `1, 1, 1, 1, 3, 1, 1, 3, 7, 1, 1, 5, 9, 15, 1` | **novel-candidate** (no match, 2026-10-28); its rows repeat by the reduction to `h₀` |
| Mersenne castles | growth constants `ρ_cons(h₀)`, `h₀ = 4, 6, 8` | `3.17008648662…`, `3.64118647619…`, `3.9809365881…` | **novel-candidate** decimal expansions (no match, 2026-10-28); `ρ_cons(4)` is the largest root of `x³ − 4x² + 2x + 2`, `ρ_cons(6)` of `x⁴ − 5x³ + 4x² + 4x − 2` |
| Ridge strips and ridge castles | ridge castles of height 4 | `1, 7, 31, 118, 421, 1453, 4924` | **novel-candidate** (no match, 2026-10-16) |
| Ridge strips and ridge castles | even-block ridge castles of height 4 | `1, 7, 25, 70, 209, 697, 2390` | **novel-candidate** (no match, 2026-10-16) |
| Ridge strips and ridge castles | even-block ridge castles of height 5 | `0, 0, 10, 104, 604, 2836, 12630` | **novel-candidate** (no match, 2026-10-16) |
| Signed tower count P(k, ·) rows | `P(2, L)` | `1, 1, 3, 9, 19, 33, 59, 121, 259, 529` | **novel-candidate** (no match, 2026-10-16) |
| Signed tower count P(k, ·) rows | `P(3, L)` | `1, 0, −4, −16, −40, −64, −32, 192, 832, …` | **novel-candidate** (signed and absolute values, no match, 2026-10-16) |
| Signed tower count P(k, ·) rows | `P(4, L)` | `1, 1, 5, 25, 85, 225, 541, 1385, 3973` | **novel-candidate** (no match, 2026-10-16) |
| Signed tower count P(k, ·) rows | `P(5, L)` | `1, 0, −6, −36, −140, −384, −680, −112, 5040, …` | **novel-candidate** (signed and absolute values, no match, 2026-10-16) |
| Signed tower count P(k, ·) rows | `P(6, L)` | `1, 1, 7, 49, 231, 833, 2583, 7889, 26503, …` | **novel-candidate** (no match, 2026-10-16); `char_6 = (x³−4x²+4x−8)(x⁴−3x³+8x²−4x+8)`, largest root `2ψ²` ([[plastic-number](pages/plastic-number.md)]) |
| Castles by semi-perimeter | all castles (bargraphs) | `1, 2, 5, 13, 35, 97, 275, 794, 2327` | **interlink** → [A082582](https://oeis.org/A082582) (`= A082582(s)`, bargraphs by semi-perimeter; no castle reading, 2026-10-16) |
| Castles by semi-perimeter | castles by `(s, w)` | rows `1; 1,1; 1,3,1; 1,5,6,1; …` | **interlink** → [A271942](https://oeis.org/A271942) (rows checked for `s ≤ 16`; the entry does not give the Narayana form) |
| Castles by semi-perimeter | even-block castles | `0, 1, 3, 7, 17, 47, 137, 400, 1168, 3450, 10338` | **novel-candidate** (no match, 2026-10-16) |
| Castles by semi-perimeter | signed castles `Σ(-1)^blocks` | `-1, 0, 1, 1, -1, -3, -1, 6, 9, -5, -29, -20, 55` | **novel-candidate** (signed, negated and absolute values, no match, 2026-10-16) |
| Castles by semi-perimeter | even-block convex castles | `0, 1, 3, 7, 17, 44, 116, 305, 799, 2091` | **novel-candidate** (no match, 2026-10-16) |
| Castles by semi-perimeter | signed convex castles | `-1, 0, 1, 1, 0, -1` (period 6) | periodic, not searched |
| Castles by semi-perimeter | castles of height 5 with no 1 next to a 2 and no 4 next to a 5, silver by semi-perimeter | `1, 7, 26, 74, 196, 525, 1421, 3809, 10040, 26102, 67250` (from `s = 6`) | **novel-candidate** (no match, 2026-10-11 and 2026-10-22), [[semi-perimeter-growth-census](pages/semi-perimeter-growth-census.md)] |
| Prime castles by area | prime convex castles `U` | `1, 1, 2, 3, 5, 8, 12, 19, 28, 42, 61, 90` | **novel-candidate** (no match, 2026-10-16) |
| Prime castles by area | non-convex prime castles `F_{n−1} − U` | `1, 2, 6, 13, 28, 54, 106, 194` (from `n = 8`) | **novel-candidate** (no match, 2026-10-16) |
| Prime castles by area | `U` by width | rows `1; 1; 1,1; 1,2; 1,3,1; 1,4,3; 1,5,5,1` | **novel-candidate** (no match, 2026-10-16) |
| Prime castles by area | convex castles with first column not at height 1 | `1, 2, 4, 7, 12, 20, 32, 51, 79` | **interlink** → [A342528](https://oeis.org/A342528) (`= A342528(n−1) = A001523(n) − A001523(n−1)`, checked for `n ≤ 1001` against the two b-files; neither entry cites the other, 2026-10-16) |
| Prime castles by area | castles of area `n` up to rearranging prime factors | `1, 2, 3, 5, 9, 15, 26, 45, 78, 134, 233` (from `n = 1`) | **novel-candidate** (no match, 2026-10-16; [A228645](https://oeis.org/A228645) agrees for 10 terms and differs at the 11th, 232 against 233), [[signed-prime-castles](pages/signed-prime-castles.md)] |
| Prime castles by area | prime parity splits (all and convex) | on the two pages | **novel-candidate** (no match, 2026-09-22) |
| Prime castles by area | signed castles by area `even − odd` | `-1, 0, 0, 2, 0, 2, -4, 2, -12, 10, -20, 38` (from `n = 1`; 300 terms computed) | **novel-candidate** (no match, 2026-10-16), [[castle-row-raising-equation](pages/castle-row-raising-equation.md)] |
| Prime castles by area | signed growth constant `ρ` and prefactor `C` | `1.62382967400459...`, `0.09850917497311...` | **novel-candidate** decimal expansions (no match, 2026-10-16) |
| Prime castles by area | second signed singularity `q_1` | `-0.82027198` | **novel-candidate** (no match for the digits `8, 2, 0, 2, 7, 1, 9, 8`, 2026-10-16), [[castle-q-bessel-closed-form](pages/castle-q-bessel-closed-form.md)] |
| Prime castles by area | castles by area and peaks | rows `1; 1,1; 1,3; 1,7; 1,14,1; 1,26,5` | **novel-candidate** (no match, 2026-10-16) |
| Prime castles by area | one-peak castles | `1, 3, 7, 14, 26, 46, 79, 133` | **interlink** → [A001924](https://oeis.org/A001924) (`= A001924(n−1)`; the entry has no reading by compositions) |
| Classical polyomino families among castles, by area | signed monotone castles `even − odd` | `-1, 0, 0, 1, 0, 2, 0, 2, -1, 4, -2, 4, -4, 6` | **novel-candidate** (signed, negated and absolute values, no match, 2026-10-16) |
| Odd-block counts, parity-refined area, and joint block tables | `A^o(w, h)` rows, `h = 3..7` | `h = 3`: `1, 5, 16, 44, 122, 358, 1082, 3274` | **novel-candidate** (`h = 3, 4`: no match, 2026-10-16; `h = 5…7`: 2026-09-26) |
| Odd-block counts, parity-refined area, and joint block tables | columns `A^o(4..6, h)`, `A^e(5, h)`, `A^e(6, h)` | `A^o(4, h)`: `1, 5, 44, 58, 247, 223, 738, 564` | **novel-candidate** (`A^o(4, ·)`: no match, 2026-10-16; others: 2026-09-26) |
| Odd-block counts, parity-refined area, and joint block tables | even, odd, convex, vee, non-convex and strict-vee castles by area, split by parity, and their signed differences | on the page | **novel-candidate** (no match, 2026-09-26) |
| Odd-block counts, parity-refined area, and joint block tables | castles by area and blocks, triangle | rows `1; 1,1; 1,2,1; 1,4,2,1; 1,6,6,2,1` | **novel-candidate** (no match, 2026-10-16; [A319421](https://oeis.org/A319421) and [A092479](https://oeis.org/A092479) agree on the first five rows, and the sixth row is `1, 9, 12, 7, 2, 1`) |
| Odd-block counts, parity-refined area, and joint block tables | three-, four- and five-block columns; other cells by blocks and peaks | on the page | **novel-candidate** (no match, 2026-09-26) |
| Odd-block counts, parity-refined area, and joint block tables | castles of width `w` and height `h` with `h + 1` blocks | `h = 3`: `3, 21, 84, 252, 630, 1386` (from `w = 3`) | **interlink** → [A253943](https://oeis.org/A253943) at `h = 3` (`= A253943(w+2) = 3 C(w+3, 6)`); `h = 4`, `5, 45, 225, 825, 2475, 6435`: **novel-candidate** (no match, 2026-10-16) |
| Odd-block counts, parity-refined area, and joint block tables | castles of width `w` and height `h` by blocks, triangles `h = 3, 4`, and the column `h + 2` | `h = 3` rows from `b = 3`: `1; 5; 15,3,1; 35,21,9; 70,84,51,5,1` | **novel-candidate** (`h = 3`: no match, 2026-10-16) |
| Half-sum rows | `K_2` | `1, 5, 18, 60, 202, 702, 2508, 9136, 33742, 125934` | **novel-candidate** (no match, 2026-10-16) |
| Half-sum rows | `K_3` | `3, 27, 149, 671, 2755, 10833, 41679, 158465, 598681` | **novel-candidate** (no match, 2026-10-16) |
| Half-sum rows | `bhalf_4` | `1, 9, 51, 241, 1069, 4671, 20353, 88383, 381583, 1635893` | **novel-candidate** (no match, 2026-10-16) |
| Half-sum rows | `K_5` | `10, 142, 1210, 8222, 49806, 283570, 1557158, 8354490` | **novel-candidate** (no match, 2026-10-16) |
| Half-sum rows | dyadic half-sum `4^w half_h(w)`, `h = 2..5`, and the numerators of `H_2`, `1, 7, 63, 231, 3131, 10929` | on the page | **novel-candidate** (numerators of `H_2`, checked against `Σ_k C(2k, k) 4^{−k} A^e(w − k, 2)`: no match, 2026-10-16; others: 2026-09-23) |
| Tree castles by area at fixed height | height at most 8 | `1, 2, 4, 7, 12, 21, 37, 65, 113, 197, 345, 604, 1056, 1846` | **novel-candidate** (no match, 2026-10-16) |
| Sandpile groups | castles with trivial group (the tree castles, in both models) | `1, 2, 3, 5, 8, 13, 22, 37, 63, 108, 186, 322, 559, 973, 1697, 2964` | **interlink** → [A005683](https://oeis.org/A005683) Twopins positions (`= A005683(n+2)`; the formula agrees with the b-file for `n ≤ 38`, 2026-10-16) |
| Sandpile groups | castles with cyclic `K_sink` | `1, 2, 3, 6, 10, 20, 36, 72, 134, 264, 503, 997, 1933, 3791, 7338, 14329` | **novel-candidate** (no match, 2026-10-16) |
| Sandpile groups | distinct groups `K_sink` among castles of `n` cells | `1, 1, 1, 2, 2, 3, 3, 4, 6, 8, 10, 13, 18, 25, 34, 48` | **novel-candidate** (no match, 2026-10-16) |
| Sandpile groups | castles with cyclic `K_tide` | `1, 2, 3, 6, 10, 20, 36, 72, 135, 268, 513, 1015, 1975, 3902, 7631, 15028` | **novel-candidate** (no match, 2026-10-16) |
| Sandpile groups | distinct groups `K_tide` among castles of `n` cells | `1, 1, 1, 2, 2, 4, 4, 7, 9, 14, 18, 27, 38, 56, 78, 113` | **novel-candidate** (no match, 2026-10-16) |
| Fibonacci castle sub-families | balanced castles | `1, 2, 4, 7, 12, 18, 27, 38, 52, 68, 89, 112` | **interlink** → [A049703](https://oeis.org/A049703) (`= A049703(w)`; the entry is defined only as `A005598(n)/2`, with no comments, 2026-10-16) |
| Fibonacci castle sub-families | `(1, 3)`-RLL castles | `1, 2, 4, 7, 10, 15, 22, 32, 47, 69` | **known** → [A003410](https://oeis.org/A003410) (`= A003410(w)` for `w ≥ 4` and `A003410(w) − 1` for `w ≤ 3`; the entry counts the binary words with no `11` and no `0000`, the towers); **interlink** → [A226136](https://oeis.org/A226136), whose 36 terms equal the castle counts and which gives the castle g.f. only as a conjecture (2026-10-16) |
| Fibonacci castle sub-families | `(1, 7)`-RLL castles | `1, 2, 4, 7, 12, 20, 33, 54, 86, 138, 221` | **novel-candidate** (no match, 2026-10-16) |
| Fibonacci castle sub-families | `(2, 7)`-RLL castles | `1, 2, 3, 5, 8, 12, 18, 27, 38, 54, 78` | **novel-candidate** (no match, 2026-10-16) |
| Fibonacci castle sub-families | `(2, 10)`-RLL castles | `1, 2, 3, 5, 8, 12, 18, 27, 40, 59, 87, 126, 183` | **novel-candidate** (no match, 2026-10-16) |
| Hilbert strips and Hilbert castles | Hilbert castles of height 4 | `1, 5, 17, 51, 145, 401, 1091, 2937, 7849, 20867` | **novel-candidate** (no match, 2026-10-28; `2F_{2w+1} − 2^w − 1`; stage 4) |
| Hilbert strips and Hilbert castles | Hilbert castles of height 5 | `1, 7, 33, 137, 535, 2015, 7415, 26863, 96267` | **novel-candidate** (no match, 2026-10-28) |
| Hilbert strips and Hilbert castles | Hilbert castles of height 6 | `1, 9, 55, 295, 1481, 7147, 33617, 155365` | **novel-candidate** (no match, 2026-10-28) |
| Hilbert strips and Hilbert castles | Hilbert castles of height 7 | `1, 11, 83, 549, 3393, 20129, 116239, 658731` | **novel-candidate** (no match, 2026-10-28) |
| Hilbert strips and Hilbert castles | even-block / odd-block Hilbert castles of height 4 | `1, 5, 16, 44, 114, 288, 721, 1805, …` / `0, 0, 1, 7, 31, 113, 370, 1132, …` | **novel-candidate** (no match, 2026-10-28; heights 5, 6, 7 no match either; at height 3 every Hilbert castle has an odd number of blocks, `2^w − 1` = A000225) |
| Hilbert strips and Hilbert castles | the Hilbert word array by antidiagonals (columns: Nacin's entries) | `1, 1, 0, 1, 1, 0, 1, 2, 1, 0, 1, 3, 2, 1, 0, …` | **novel-candidate** (no match in either reading order, 2026-10-28; stage 4) |
| Hilbert strips and Hilbert castles | the Hilbert castle array `A_hilbert(w, h)` by antidiagonals | `1, 1, 1, 1, 1, 1, 1, 3, 1, 1, 1, 5, 7, 1, 1, …` | **novel-candidate** (no match in either reading order, 2026-10-28) |
| m-disparate castles | 2-disparate castles of heights 5, 6, 7 | `1, 6, 20, 58, 158, 414, …`; `1, 8, 38, 156, 596, …`; `1, 10, 62, 332, 1652, …` | **novel-candidate** (no match, 2026-10-28) |
| m-disparate castles | 3-disparate castles of height 6, and the m-disparate castles of height `m + 3` for every `m ≥ 3` | `1, 6, 18, 46, 114, 272, 638, 1476` | **novel-candidate** (no match, 2026-10-28; `2(A006356(w) − F_{w+2})`, `w ≥ 2`; stage 4) |
| m-disparate castles | 3-disparate castles of height 7 | `1, 8, 34, 124, 426, 1398, 4486` | **novel-candidate** (no match, 2026-10-28) |
| m-disparate castles | even-block / odd-block 2-disparate castles of height 4 | `1, 4, 7, 10, 15, 22, 34, 54, …` / `0, 0, 1, 4, 9, 18, 32, 54, …` | **novel-candidate** (no match, 2026-10-28; heights 5 and 6 no match either) |
| m-disparate castles | 2-disparate strips on 6 and 7 heights, 3-disparate strips on 7 heights | `1, 6, 20, 68, 230, …`; `1, 7, 30, 130, 562, …`; `1, 7, 20, 62, 186, …` | no match, 2026-10-28 (strips, not castle families) |
| Multi-interpretation hub | A005251, the four readings | - | **interlink**; the entry states none of the four readings (checked 2026-10-16) |
| Strip Perron-root sequences | quadratic strips off the line `p₂ = 1`, fields `Q(√17)`, `Q(√21)`, `Q(√6)`, `Q(√7)`, `Q(√33)` | - | **unchecked**; several strip matrices reach each field, so a field has no single count sequence to search |
| Von Neumann castles and Ackermann castles | the columns of the skyline whose first `2^n − 1` columns are `vN(n)`, `s_2(i) + (i mod 2)` | `2, 1, 3, 1, 3, 2, 4, 1, 3, 2, 4, 2, 4, 3, 5` from `i = 1` | **novel-candidate** (no match, 2026-10-28, nor with a leading `0` for `i = 0`); `= A000120(i) + A000035(i)`, its even and odd terms are `A000120(j)` and `A000120(j) + 2`, [[von-neumann-castles](pages/von-neumann-castles.md)] |
| Von Neumann castles and Ackermann castles | the `m` with an even-block Ackermann castle `ack(m)` (A116549(`m`) even) | `1, 3, 4, 6, 9, 11, 12, 14, 17, 19, 20, 22, 25, 27, 28, 30` | **novel-candidate** (no match, 2026-10-28); the complement of [A372325](https://oeis.org/A372325), the odd-block ones (*Equal to an entry …* below), [[von-neumann-castles](pages/von-neumann-castles.md)] |
| Von Neumann castles and Ackermann castles | the areas of `ack(m)` | `1, 2, 3, 6, 4, 7, 8, 11, 9, 12, 13, 16, 14, 17, 18, 21` from `m = 0` | **novel-candidate** (no match, 2026-10-28, nor without the first term); `area(m) = width(ack(m)) + Σ area(k)` over the binary 1s `k` of `m` (checked for `m < 2^16`); terms in `bin/python/von_neumann_castles-run.log` item [6], not on the page or in the catalog |
| Other rows | `A^e(w, 3)`, the even-block castles of height 3, `0, 0, 3, 21, 89, 307, 977, 3031, …` ([[new-sequence-fw3](pages/new-sequence-fw3.md)]): **novel-candidate** (no match, 2026-11-26). | - | (status in the text) |
| Other rows | The rows `A^e(w, 4) = 1, 7, 31, 117, 439, 1729, 7063, 29201, …`, `A^e(w, 5) = 0, 0, 10, 122, 906, 5478, 30274, …` and `A^e(w, 6) = 1, 11, 76, 448, 2630, 16126, 101654, …` of the array `A^e(w, h)`: **novel-candidate** (no match, 2026-10-16). | - | (status in the text) |
| Other rows | The odd-block rows `A^o(w, 3) = 1, 5, 16, 44, 122, 358, 1082, 3274, …` and `A^o(w, 4) = 0, 0, 6, 58, 342, 1638, 7134, …`: **novel-candidate** (no match, 2026-10-16). | - | (status in the text) |
| Other rows | Columns of width 3 ([[sum-of-three-cubes-castles](pages/sum-of-three-cubes-castles.md)]): `A^e(3, 2m) = 10m² − 5m + 1 = 5m(2m − 1) + 1`, `6, 31, 76, 141, 226, 331, 456, 601, 766, 951, …`: **novel-candidate** (no match by terms, 2026-10-16; it is `A080860(−m)`). `A^o(3, 2n+1) = 10n² + 5n + 1`, `1, 16, 51, 106, 181, 276, …`: **interlink** → [A080860](https://oeis.org/A080860) (`= A080860(n)`). `A^e(3, 2m+1) = C(2m+1, 2) = m(2m+1)`: **known**, the second hexagonal numbers [A014105](https://oeis.org/A014105). `A^o(3, 2m) = C(2m, 2) = m(2m − 1)`: **known**, the hexagonal numbers [A000384](https://oeis.org/A000384). The interleaved columns `A^e(3, h)` (`6, 3, 31, 10, 76, 21, …` from `h = 2`), `A^o(3, h)` (`1, 1, 16, 6, 51, 15, …` from `h = 1`) and `A^e(4, h)` (`10, 21, 117, 122, 448, 367, 1131, 820, …` from `h = 2`): **novel-candidate** (no match, 2026-10-16). `A^e(4, h)` is `(4h−3)(4h²−3h+2)/6` at even `h` and `(h−1)(8h²−4h+3)/6` at odd `h` (checked `h < 30`). | - | (status in the text) |
| Other rows | `\|P(k, L)\|` in the tower height `k` at fixed `L ≥ 5` ([[castle-eigenvalue-oeis-crosswalk](pages/castle-eigenvalue-oeis-crosswalk.md)]): `\|P(k, 5)\| = 1, 0, 33, 64, 225, 384, 833, 1280, 2241, …` and `\|P(k, 6)\| = 1, 8, 59, 32, 541, 680, 2583, 3520, …` from `k = 0`: **novel-candidate** (no match, 2026-10-16). The rows in `L` are in the section *Signed tower count P(k, ·) rows*. | - | (status in the text) |
| Other rows | The parity-refined sequences by area (even and odd; convex, vee, non-convex and strict-vee) ([[castle-by-area](pages/castle-by-area.md)]): **novel-candidate**, searched 2026-09-26; terms on [[odd-castles-and-block-tables](pages/odd-castles-and-block-tables.md)]. | - | (status in the text) |
| Other rows | The towers of width `w ≥ 6` by number of blocks `b` ([[tower-heap](pages/tower-heap.md)]): `w = 6`: `1, 21, 161, 721, 2331, 6083, …`; `w = 7`: `1, 28, 280, 1582, 6244, 19348, …` from `b = 0`: **novel-candidate** (no match, 2026-10-16). | - | (status in the text) |
| Other rows | The denominators of the Jacobi-Perron convergents of `2ψ²` ([[castle-eigenvalue-oeis-crosswalk](pages/castle-eigenvalue-oeis-crosswalk.md)]): `1, 1, 2, 4, 47, 53, 104, 204, 2409, 2717, 5330, …`: **novel-candidate** (no match, 2026-10-16). | - | (status in the text) |
| Euler castles | Euler castles by area; even-block, odd-block, signed | `1, 1, 2, 2, 3, 4, 5, 6, 8, 10, 12, 15` | **known** → [A000009](https://oeis.org/A000009) (Perry's gapless-partition comment), [A067661](https://oeis.org/A067661), [A067659](https://oeis.org/A067659), [A010815](https://oeis.org/A010815) (checked 2026-10-28; stage 4, skipped) |
| Euler castles | by semi-perimeter; signed | `1, 1, 2, 3, 5, 8, 13, 21` / `−1, −1, 0, 1, 1, 0` | **known** → [A000045](https://oeis.org/A000045)(`s − 1`), `−`[A010892](https://oeis.org/A010892)(`s − 2`) |
| Totient castles | totient castles of height 3 | `1, 4, 12, 33, 86, 218, 543, 1338, 3274, 7975` | **novel-candidate** (no match, 2026-10-28); `= A001333(w + 1) − F_{w+2}`, proved |
| Totient castles | totient castles of heights 4, 5, 6 | `h = 4`: `1, 4, 16, 55, 184, 590, 1859, 5754` | **novel-candidate** (no match for any of the three, 2026-10-28) |
| Totient castles | even-block totient castles, heights 3 and 4 | `0, 0, 3, 14, 39, 100, 259, 652` / `1, 4, 12, 32, 95, 298, 938, 2898` | **novel-candidate** (no match, 2026-10-28) |
| Totient castles | totient strips, `h = 4…7` | `h = 4`: `4, 11, 33, 96, 283, 829, 2436, 7147` | **novel-candidate** (no match for any, with or without a leading 1, 2026-10-28) |
| Totient castles | signed totient castles by area | `−1, 0, 0, 1, −2, −3, −8, −6, −12, −6, −22` | **novel-candidate** (signed and negated, no match, 2026-10-28) |
| Totient castles | the Euler product `Λ` | `0.67846225243…` | **novel-candidate** decimal expansion (no match for 12 digits, 2026-10-28) |
| Totient castles | growth by width at `h = 4…8` | `2.9354323`, `3.9172860`, `4.1746638`, `5.2572382`, `5.7697533` | `h = 4`: no match for 8 digits (2026-10-28); `h = 5…8` unsearched |
| Other rows | open-stroke castles by height ([[konigsberg-castles](pages/konigsberg-castles.md)]): all, even widths, even-block, odd-block | `3, 33, 137, 377, 831, 1593, 2773, 4497` | **novel-candidate** (no match for any of the four, 2026-10-28); a quartic in `h` for `h ≤ 12`, computed only |
| Other rows | open-stroke castles by width at heights 2 and 3 | `1, 3, 3, 6, 3, 10, 1, 5, 0, 1` | **novel-candidate** (finite rows, no match, 2026-10-28) |
| Brick-wall castles | even-block, heights 3 to 6 | `h = 3`: `3, 21, 84, 257, 695, 1826, 4869, 13153` (from `w = 5`) | **novel-candidate** (no match for any of the four, 2026-10-29) |
| Brick-wall castles | signed, heights 3 to 6 | `h = 3`: `−1, −5, −12, −15, −1, 32, 49, −17, −184, −303` (from `w = 3`) | **novel-candidate** (no match for any, with either sign, 2026-10-29) |
| Keystone castles | by height (triangle) | `1; 1, 1; 1, 4, 1; 1, 12, 8, 1; 1, 33, 43, 12, 1` | **novel-candidate** (no match, nor reversed rows, nor columns `h = 3, 4`, 2026-10-29; stage 4) |
| Keystone castles | even-block, height 2 | `1, 3, 7, 17, 44, 116, 305, 799, 2091, 5473` (from `w = 2`) | **novel-candidate** (no match, 2026-10-29); `(F(2w − 1) − 1 + S_key(w, 2))/2`, the signed count of period 6 |
| Keystone castles | even-block, height 3 | `3, 21, 99, 417, 1683, 6621` (from `w = 4`) | **novel-candidate** (no match, 2026-10-29) |
| Keystone castles | height 2, by cells | `1, 0, 2, 1, 4, 3, 7, 8, 13, 17, 25, 35, 49` (from `n = 4`) | **known as a transform** (no match as a sequence, 2026-10-30): g.f. `q⁴/((1 − q²)(1 − q² − q³ − q⁴ + q⁶))`, the A143438 expansion convolved with `1/(1 − q²)`; growth Lehmer's Salem number `1.401268` of degree 6 (stage 4, the A143438 comment) |
| Keystone castles | growth by cells and its reciprocal | `1.46274945341…`, `0.68364407702…` | **novel-candidate** constants (no match, 2026-10-30; stage 4, after the A393774 edit) |
| Keystone castles | growth by cells at height 2, Lehmer's Salem number of degree 6 | `1.40126836793…` | **novel-candidate** constant (no match, 2026-10-30; stage 4) |
| Orbital castles | even-block orbital castles of height 4, by width `w = 2…12` | `1, 1, 3, 5, 13, 15, 25, 31, 33, 27, 25` | no match (2026-10-31); periodic in `w` from `w = 2h` |
| Orbital castles | even-block orbital castles of height 5, by width `w = 4…12` | `4, 2, 16, 14, 52, 46, 92, 98, 108` | no match (2026-10-31); periodic in `w` from `w = 2h` |

### No match in the first mining pass (`raw/oeis-pe502/mine-notes.md`, `crosslink-avenues.md`, `vein9-area.md`)

- The rows `A^e(·, h)` for `h = 3, 4, 5` (recurrence orders 6, 9, 11) and the columns `A^e(w, ·)` for `w = 3, 4, 5`.
- The rows `A^o(·, h)` for `h = 3, 4, 5` (orders 5, 9, 11): "No OEIS match" (Vein 8).
- The block-count distribution of the castles of height `h ≥ 2`: "a new 2D table (no OEIS match)" (Vein 7).
- The towers by blocks, rows `w = 6, 7`: "new" (Tier 2).
- The castles by area split by block parity (even, odd, `cev`, `cod`: "four new sequences"), the strict-vee castles by area, `0, 0, 0, 0, 1, 3, 8, 17, 34, 60, 107, 175, 285, 445, 691, …` ("NEW sequence"), and "The 6 parity-refined variants ... are all new" (Veins 9, 9b).

### Equal to an entry that does not state the castle reading (interlinks)

| catalog section | object | entry, as recorded |
|---|---|---|
| Castles by area with bounded height: the n-nacci family | height 2 | **interlink** → [A000071](https://oeis.org/A000071) (`= A000071(n+1) = F_{n+1} − 1`) |
| Castles by area with bounded height: the n-nacci family | height at most 3 | **interlink** → [A000073](https://oeis.org/A000073) (`= A000073(n+2)`) |
| Castles by area with bounded height: the n-nacci family | height at most 4 | **interlink** → [A000078](https://oeis.org/A000078) (`= A000078(n+3)`) |
| Castles by area with bounded height: the n-nacci family | height at most 5 | **interlink** → [A001591](https://oeis.org/A001591) (`= A001591(n+4)`) |
| Castles by area with bounded height: the n-nacci family | height exactly 3 | **interlink** → [A000100](https://oeis.org/A000100) (`= A000100(n)`; compositions with largest part 3) |
| Castles by area with bounded height: the n-nacci family | height exactly 4 | **interlink** → [A000102](https://oeis.org/A000102) (`= A000102(n)`) |
| Castles by area with bounded height: the n-nacci family | height exactly 5 | **interlink** → [A006979](https://oeis.org/A006979) (`= A006979(n)`) |
| Castles by area with bounded height: the n-nacci family | height exactly 6 | **interlink** → [A006980](https://oeis.org/A006980) (`= A006980(n)`, offset 6) |
| Castles by area with bounded height: the n-nacci family | exact height, by `(n, h)` | **interlink** → [A048004](https://oeis.org/A048004) (`T(n − 1, h − 1)`, through the run reading: a column of height `c` as a run of `c − 1` 1s) |
| Tower-spacing skylines | `(h=2, g=2)` | **interlink** → [A005251](https://oeis.org/A005251) (`= A005251(w+3)`; the section *Multi-interpretation hub*) |
| Tower-spacing skylines | `(h=3, g=2)` | **interlink** → [A202882](https://oeis.org/A202882) (`= A202882(w+1)`; Hardin) |
| Tower-spacing skylines | `(h=4, g=2)` | **interlink** → [A203094](https://oeis.org/A203094) (`= A203094(w+1)`; Hardin) |
| Tower-spacing skylines | `(h=5, g=2)` | **interlink** → [A203184](https://oeis.org/A203184) (`= A203184(w+1)`; Hardin) |
| Tower-spacing skylines | `(h=6, g=2)` | **interlink** → [A203050](https://oeis.org/A203050) (`= A203050(w+1)`; Hardin) |
| Tower-spacing skylines | `(h=2, g=3)` | **interlink** → [A005252](https://oeis.org/A005252) (`= A005252(w+3)`) |
| Tower-spacing skylines | `(h=2, g=4)` | **interlink** → [A005253](https://oeis.org/A005253) (`= A005253(w+3)`) |
| Tower-spacing skylines | `(h=2, g=5)` | **interlink** → [A005689](https://oeis.org/A005689) Twopins positions (`= A005689(w+6)`) |
| Tower-spacing skylines | `(h=2, g=6)` | **interlink** → [A098574](https://oeis.org/A098574) (`= A098574(w+6)`) |
| Tower-spacing skylines | `(h=2, g=7)` | **interlink** → [A217838](https://oeis.org/A217838) (`= A217838(w)`; 0..1 arrays, "minimum of 7 adjacent elements") |
| Tower-spacing skylines | the row `h = 2`, by `(w, g)` | **interlink** → [A217839](https://oeis.org/A217839) (`T(w, g) = spacing_g(w, 2)`; Hardin's 0..1 minimum-filter table) |
| Tower-spacing skylines | `(h=3, g=3)` | **interlink** → [A217878](https://oeis.org/A217878) (0..2 arrays, "minimum of 3 adjacent elements") |
| Tower-spacing skylines | `(h=3, g=4)` | **interlink** → [A217879](https://oeis.org/A217879) (0..2, minimum of 4) |
| Tower-spacing skylines | `(h=3, g=5)` | **interlink** → [A217880](https://oeis.org/A217880) (0..2, minimum of 5) |
| Tower-spacing skylines | `(h=3, g=6)` | **interlink** → [A217881](https://oeis.org/A217881) (0..2, minimum of 6) |
| Tower-spacing skylines | `(h=4, g=3)` | **interlink** → [A217949](https://oeis.org/A217949) (0..3, minimum of 3) |
| Tower-spacing skylines | `(h=4, g=4)` | **interlink** → [A217950](https://oeis.org/A217950) (0..3, minimum of 4) |
| Tower-spacing skylines | `(h=4, g=5)` | **interlink** → [A217951](https://oeis.org/A217951) (0..3, minimum of 5) |
| Tower-spacing skylines | `(h=4, g=6)` | **interlink** → [A217952](https://oeis.org/A217952) (0..3, minimum of 6) |
| Tower-spacing skylines | `(h=5, g=3)` | **interlink** → [A228457](https://oeis.org/A228457) (0..4 arrays, "maxima of three adjacent elements") |
| Tower-spacing skylines | `(h=6, g=3)` | **interlink** → [A228458](https://oeis.org/A228458) (0..5, maxima of three) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | first column at height 1 | **interlink** → [A000129](https://oeis.org/A000129) Pell numbers (`= P⋆_w`; width g.f. `x/(1−2x−x²)`) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | any first column | **interlink** → [A001333](https://oeis.org/A001333) Pell-Lucas numbers (`= A001333(w+1)`) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | both end columns at height 1 | **interlink** → [A171842](https://oeis.org/A171842) (`= A171842(w−1)`, "Motzkin n-paths of height <= 2"; [[motzkin-castles](pages/motzkin-castles.md)]) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | **Pell castles**: first column at height 1, height 3 | **interlink** → [A094706](https://oeis.org/A094706) (`= A094706(w−2) = P⋆_w − 2^{w−1}`, g.f. `x³/((1−2x−x²)(1−2x))`, proved; the entry has no castle reading, 2026-10-16) and column 2 of [A283595](https://oeis.org/A283595) (Motzkin prefixes by height, row `w − 1`); [[pell-castle](pages/pell-castle.md)] |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | any first column, height 3 | **interlink** → [A106514](https://oeis.org/A106514) (`= A106514(w−1)`, g.f. `x(1−x)/((1−2x)(1−2x−x²))`, proved) |
| The Pell castle strip: 1-smooth strips on {1, 2, 3} | both end columns at height 1, height 3 | **interlink** → column 2 of [A097862](https://oeis.org/A097862) (Motzkin paths by height, row `w − 1`; g.f. `x⁵/((1−x)(1−2x)(1−2x−x²))`, the partial sums of the Pell castles shifted by 2; no match as a sequence of its own, 2026-10-16) |
| 1-smooth castles of height h | `smooth(w, h)`, first column at height 1, height `h` | **interlink** → column `h − 1` of [A283595](https://oeis.org/A283595) (Motzkin prefixes by height, row `w − 1`; checked for `h ≤ 7`, `w ≤ 14`). As a sequence of its own, the row `h = 4` agrees with [A378383](https://oeis.org/A378383) for `w ≤ 10` and differs at `w = 11` (5205 against 5206), so it has no match (2026-10-16); the row `h = 2` is [A000225](https://oeis.org/A000225)(`w − 1`); the row `h = 6` agrees with [A122611](https://oeis.org/A122611), the expansion of `1/η_12`, for `w = 6, …, 11` and differs at `w = 12` (6038 against 6039), because the g.f. is `x^h/(η_{2h} + x^h)`; the rows `h = 5…12` have no match (2026-10-22) |
| 1-smooth castles of height h | `strips(w, 4)` | **interlink** → [A001519](https://oeis.org/A001519) (`= A001519(w) = F_{2w−1}`) |
| 1-smooth castles of height h | `strips(w, 5)` | **interlink** → [A057960](https://oeis.org/A057960) (`= A057960(w−1)`) |
| 1-smooth castles of height h | `strips(w, 6)` | **interlink** → [A085810](https://oeis.org/A085810) (`= A085810(w)`, corridor of height 5) |
| 1-smooth castles of height h | even-block / odd-block / signed, `h = 2` | **interlink** → [A038505](https://oeis.org/A038505)(`w`), [A038503](https://oeis.org/A038503)(`w`) `− 1` and [A077860](https://oeis.org/A077860)(`w − 2`): deleting the first column gives all castles of height 2 and width `w − 1`, which the comments on A038505 and A038503 count by parity |
| 1-smooth castles of height h | both end columns at height 1, height `h` | **interlink** → column `h − 1` of [A097862](https://oeis.org/A097862) (row `w − 1`, checked for `h ≤ 7`, `w ≤ 14`; g.f. `x^{2h−1}/(χ_h χ_{h−1})`) |
| 1-smooth castles of height h | any first column, height `h = 4…12` | **interlink** → [A188866](https://oeis.org/A188866)`(h − 1, w) − A188866(h − 2, w)`, the difference of two rows of the smooth-word table; as sequences of their own no match for `h = 4…12` (2026-10-22) |
| 1-smooth castles of height h | last column within 1 of the first (cyclic), height `h` | **interlink** → [A002426](https://oeis.org/A002426)(`w`) for `w ≤ 2h − 1` (central trinomial coefficients); the rows `h = 3, 4` have no match from `w = 2h` on (2026-10-22) |
| m-smooth castles of height h | strips on the diagonal `h = m + 2`, `m = 2` | **interlink** → [A007482](https://oeis.org/A007482) (`= A007482(w−1)`, g.f. `1/(1−3x−2x²)`) |
| m-smooth castles of height h | strips, `h = m + 2`, `m = 3` | **interlink** → [A015530](https://oeis.org/A015530) (`= A015530(w)`, "Expansion of x/(1 - 4*x - 3*x^2)") |
| m-smooth castles of height h | strips, `h = m + 2`, `m = 4` | **interlink** → [A015537](https://oeis.org/A015537) (`= A015537(w)`, "Expansion of x/(1 - 5*x - 4*x^2)") |
| m-smooth castles of height h | strips, `m = 2`, `h = 5` | **interlink** → [A088132](https://oeis.org/A088132)(`w − 1`) (g.f. `(1 − x)/(1 − 4x + x³)`; the entry has no walk reading, 2026-10-22) |
| m-smooth castles of height h | first column at height 1, no ceiling, `m = 2` / both end columns at height 1, no ceiling, `m = 2` | **interlink** → [A180898](https://oeis.org/A180898)(`w`) and [A104184](https://oeis.org/A104184)(`w − 1`), walks with steps `−2, …, 2` above the axis ([[banderier-nicodeme-2010-bounded-discrete-walks](pages/banderier-nicodeme-2010-bounded-discrete-walks.md)]) |
| Motzkin castles | even-block Motzkin-path castles | **interlink** → [A343386](https://oeis.org/A343386) (`= A343386(w−1)`, odd Motzkin paths; no castle reading, 2026-10-16) |
| Motzkin castles | odd-block Motzkin-path castles | **interlink** → [A107587](https://oeis.org/A107587) (`= A107587(w−1)`, even Motzkin paths) |
| Motzkin castles | signed `Σ(−1)^blocks` | **interlink** → [A343773](https://oeis.org/A343773) (`= −A343773(w−1)`; `A343773(n) = (−1)^n A007440(n+1)`, the reversion of the Fibonacci g.f.) |
| Motzkin castles | 1-smooth, first column at height 1, by width | **interlink** → [A005773](https://oeis.org/A005773) (`= A005773(w)`, Motzkin left factors and directed animals) |
| Motzkin castles | drops of at most 1, last column at height 1, by width | **interlink** → [A000108](https://oeis.org/A000108) (`= C_w`) |
| Motzkin castles | Motzkin-path castles by semi-perimeter (`s = 2…`) | **interlink** → [A023431](https://oeis.org/A023431) (`= A023431(s−2)`, Motzkin paths with no `UD` and no `UU`) |
| Motzkin castles | drops of at most 1, last column at height 1, by semi-perimeter | **interlink** → [A004148](https://oeis.org/A004148) (`= A004148(s−1)`, peakless Motzkin paths; the mirror image without double rises is Deutsch-Elizalde's RNA-secondary-structure bijection, [[deutsch-elizalde-2016-bargraphs-cornerless-motzkin](pages/deutsch-elizalde-2016-bargraphs-cornerless-motzkin.md)]) |
| Mersenne castles | castles of height 3, the 1-smooth castles of height 3 with any first column | **interlink** → [A106514](https://oeis.org/A106514) (`= A106514(w − 1)`; the entry has neither the 1-smooth nor the consonance reading, 2026-10-28) |
| Ridge strips and ridge castles | ridge strips, `h = 3` | **interlink** → [A001333](https://oeis.org/A001333) Pell-Lucas numbers (`= A001333(w+1)`) |
| Ridge strips and ridge castles | ridge strips, `h = 4` | **interlink** → [A003688](https://oeis.org/A003688) (`= A003688(w+1)`) |
| Ridge strips and ridge castles | ridge strips, `h = 5` | **interlink** → [A015448](https://oeis.org/A015448) (`= A015448(w+1) = F_{3w+2}`) |
| Signed tower count P(k, ·) rows | `P(1, L)` | **interlink** → [A146559](https://oeis.org/A146559) (`= A146559(L+1) = Re((1+i)^{L+1})`) |
| Castles by semi-perimeter | all castles (bargraphs) | **interlink** → [A082582](https://oeis.org/A082582) (`= A082582(s)`, bargraphs by semi-perimeter; no castle reading, 2026-10-16) |
| Castles by semi-perimeter | castles by `(s, w)` | **interlink** → [A271942](https://oeis.org/A271942) (rows checked for `s ≤ 16`; the entry does not give the Narayana form) |
| Castles by semi-perimeter | castles of height 2 | **interlink** → [A077855](https://oeis.org/A077855) (`= A077855(s − 3)`; binary words whose runs of 0s are all at least 2 long; no castle reading, 2026-10-26) |
| Castles by semi-perimeter | height 3, every column 1 or 3 | **interlink** → [A130578](https://oeis.org/A130578) (`= A130578(s − 1)`; crossword rows) |
| Castles by semi-perimeter | height 4, every column 1 or 4 | **interlink** → [A209231](https://oeis.org/A209231) (`= A209231(s − 1)`) |
| Castles by semi-perimeter | height `h`, every column 1 or `h`, by `(s, h)` | **interlink** → [A388547](https://oeis.org/A388547) (`T(s − 1, h)` for `h ≥ 2`) |
| Prime castles by area | convex castles with first column not at height 1 | **interlink** → [A342528](https://oeis.org/A342528) (`= A342528(n−1) = A001523(n) − A001523(n−1)`, checked for `n ≤ 1001` against the two b-files; neither entry cites the other, 2026-10-16) |
| Prime castles by area | one-peak castles | **interlink** → [A001924](https://oeis.org/A001924) (`= A001924(n−1)`; the entry has no reading by compositions) |
| Odd-block counts, parity-refined area, and joint block tables | two-block castles by area | **interlink** → [A002620](https://oeis.org/A002620) quarter-squares (`= A002620(n)`) |
| Odd-block counts, parity-refined area, and joint block tables | three-block castles with one peak, by area | **interlink** → [A097701](https://oeis.org/A097701) (`= A097701(n−3)`) |
| Odd-block counts, parity-refined area, and joint block tables | three-block castles with two peaks, by area | **interlink** → [A002624](https://oeis.org/A002624) (`= A002624(n−5)`) |
| Odd-block counts, parity-refined area, and joint block tables | castles of width `w` and height `h` with `h + 1` blocks | **interlink** → [A253943](https://oeis.org/A253943) at `h = 3` (`= A253943(w+2) = 3 C(w+3, 6)`); `h = 4`, `5, 45, 225, 825, 2475, 6435`: **novel-candidate** (no match, 2026-10-16) |
| Tree castles by area at fixed height | height 2 | **interlink** → [A077868](https://oeis.org/A077868) (`= A077868(n−2)`, `n ≥ 2`) |
| Tree castles by area at fixed height | height at most 3 | **interlink** → [A006498](https://oeis.org/A006498) (`= A006498(n+1)`) |
| Tree castles by area at fixed height | height at most 4 | **interlink** → [A000570](https://oeis.org/A000570), tournaments determined by their score vectors (`= A000570(n+1)`) |
| Tree castles by area at fixed height | height at most 5 | **interlink** → [A079816](https://oeis.org/A079816) (`= A079816(n+1)`) |
| Tree castles by area at fixed height | height at most 6 | **interlink** → [A189593](https://oeis.org/A189593) (`= A189593(n+1)`; the composition reading proves the entry's empirical recurrence) |
| Tree castles by area at fixed height | height at most 7 | **interlink** → [A189600](https://oeis.org/A189600) (`= A189600(n+1)`) |
| Sandpile groups | castles with trivial group (the tree castles, in both models) | **interlink** → [A005683](https://oeis.org/A005683) Twopins positions (`= A005683(n+2)`; the formula agrees with the b-file for `n ≤ 38`, 2026-10-16) |
| Sandpile groups | palindromic tree castles | **interlink** → [A000931](https://oeis.org/A000931) Padovan |
| Sandpile groups | `\ | **interlink** → [A001906](https://oeis.org/A001906) `F_{2n}` (`= A001906(w)`; every block on the ground) |
| Sandpile groups | `\ | **interlink** → [A001835](https://oeis.org/A001835) (`= A001835(h)`; one block on the ground) |
| Fibonacci castle sub-families | balanced castles | **interlink** → [A049703](https://oeis.org/A049703) (`= A049703(w)`; the entry is defined only as `A005598(n)/2`, with no comments, 2026-10-16) |
| Von Neumann castles and Ackermann castles | the `m` with an odd-block Ackermann castle `ack(m)` (A116549(`m`) odd) | **interlink** → [A372325](https://oeis.org/A372325) (the terms from `n = 1`; the same self-referential rule, an even number of binary 1s at positions in the set; equal for `m < 2^16`; the entry has no castle or brace reading, 2026-10-28), [[von-neumann-castles](pages/von-neumann-castles.md)] |
| Totient castles | totient castles by area, any height | **interlink** → [A167606](https://oeis.org/A167606) (`= A167606(n)`, compositions whose adjacent parts are relatively prime; matched against the b-file for `n ≤ 40`; no comments, 2026-10-28; stage 4) |
| Totient castles | totient castles of height 2 | **interlink** → [A000071](https://oeis.org/A000071) (`= A000071(w+2)`; the Fibonacci castles) |
| Totient castles | totient strips on {1, 2, 3} | **interlink** → [A001333](https://oeis.org/A001333) Pell-Lucas numbers (`= A001333(w+1)`, as many as the 1-smooth strips) |
| Other rows | open-stroke castles at odd widths, by height | **interlink** → [A034856](https://oeis.org/A034856) (`h² + 3h − 2 = 2·A034856(h)`, proved; also `A028552(h) − 2`) |
| Other rows | open-stroke castles of height `h` at the widths `2m ≤ 2h − 4`, `2h − 2` and `2h` | **interlink** → [A002378](https://oeis.org/A002378) (`m(m + 1)`), [A033428](https://oeis.org/A033428) (`3(h − 1)²`), [A202803](https://oeis.org/A202803) (`(h − 1)(5h − 4) = A202803(h − 1)`); computed for `h ≤ 12`, no proof |
| m-disparate castles | 2-disparate castles of height 4, and the m-disparate castles of height `m + 2` for every `m ≥ 2` | **interlink** → [A019274](https://oeis.org/A019274) (`= A019274(w+2) = 2F_{w+2} − 2`, `w ≥ 2`; the entry counts recursive calls and has no word reading, 2026-10-28; stage 4) |
| m-disparate castles | 2-disparate strips on 5 heights | **interlink** → [A118649](https://oeis.org/A118649) (`= A118649(w+1)`, `w ≥ 1`, 27 terms; row sums of A106597; skipped, strips) |
| m-disparate castles | m-disparate strips on `m + 3` heights, `m ≥ 3` | **interlink** → [A052994](https://oeis.org/A052994) (`= A052994(w+2) = 2·A006356(w)`, `w ≥ 2`, 28 terms; skipped, strips) |
| Hilbert strips and Hilbert castles | Hilbert castles of height 3 | **interlink** → [A000225](https://oeis.org/A000225) (`= 2^w − 1`; dense, skipped with the castles of height 2) |
| Brick-wall castles | even-block, all heights | **interlink** → [A071688](https://oeis.org/A071688) (`= A071688(w)`; plane trees and Dyck paths with an even number of peaks, no fountain reading, 2026-10-29; stage 4) |
| Brick-wall castles | even-block and signed, height 2 | **interlink** → [A038505](https://oeis.org/A038505) (`w`), [A077860](https://oeis.org/A077860) (`w − 2`) (the height-2 rows of the 1-smooth castles with first column 1; no fountain reading) |
| Keystone castles | by cells | **interlink** → [A393774](https://oeis.org/A393774) (`= A393774(n − 1)`; the entry has only its continued fraction, 2026-10-29; stage 4) |
| Brick-wall castles | growth by cells, and the smallest zero `0.5761487691…` of `Σ (−1)^k q^{k²}/(q)_k` | **known** → [A379091](https://oeis.org/A379091) (`1.7356628245…`, `1/A347901`) and [A347901](https://oeis.org/A347901), the asymptotic constants of the fountains A005169 (2026-10-30) |
| Orbital castles | every order, width `w ≥ 2h`, by `h` | **interlink** → [A001339](https://oeis.org/A001339) (`= A001339(h − 1)`; the period is an arrangement of `{1, …, h}` containing `h`, the reflection of the entry's arrangements containing 1) |
| Orbital castles | by order `N`, width `w ≥ 2N` | **interlink** → [A121757](https://oeis.org/A121757) (`T(h − 1, N − 1) = C(h − 1, N − 1) · N!`) |
| Orbital castles | the largest cyclic rise on the heights `1, …, N` | **interlink** → [A002620](https://oeis.org/A002620) (`= A002620(N)`, the alternating high-low periods) |
| Orbital castles | up to the rotation of the period, width `w ≥ 2h`, by `h` | **interlink** → [A000522](https://oeis.org/A000522) (`= A000522(h − 1)`; started at `h`, the period is an ordered list of distinct heights from `{1, …, h − 1}`, the entry's "permutations of all subsets of an n-set") |
| Orbital castles | the alternating cyclic orders of `2m` heights, the periods of the Zigzag orbital castles | **interlink** → [A000182](https://oeis.org/A000182) (`= A000182(m)`, the tangent numbers; cut at the top height, an up-down permutation of `2m − 1` letters, `A000111(2m − 1)`; the entry has no cyclic reading, 2026-10-31) |
