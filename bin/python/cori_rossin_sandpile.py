# Cori and Rossin, "On the sandpile group of dual graphs" (Europ. J. Combin. 21, 2000), on its own examples and
# on castles. Checks: the 5-wheel's group Z/11 x Z/11 and its 121 recurrent configurations by number of empty
# vertices; the group (Z/n)^(n-2) of the complete graph K_n; the recurrent configurations of K_(n+1) against the
# parking functions; on every castle with at most 10 cells, in the sink and tide models of sandpile-group, the
# burning test against the recurrent configurations and against Dhar's forbidden-subconfiguration test; the
# identity from the degree configuration; the explicit planar dual, loops included, against the cell-side group
# on every castle with at most 12 cells; the smallest orders of nontrivial castle groups.
# Pages: wiki/pages/cori-rossin-2000-sandpile-group-of-dual-graphs.md, wiki/pages/sandpile-group.md.
from collections import Counter
from itertools import product

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ


# A graph is (n, e, root): vertices 0..n-1, e[v] a dict of edge multiplicities, no loops; the root never topples.
def graph_from_edges(n, edges, root):
    e = [Counter() for _ in range(n)]
    for u, v in edges:
        e[u][v] += 1
        e[v][u] += 1
    return n, e, root


def live(G):
    n, _, root = G
    return [v for v in range(n) if v != root]


def degrees(G):
    _, e, _ = G
    return [sum(ev.values()) for ev in e]


def stabilize(G, g):
    """Topple every live vertex holding at least its degree, until none does; return (config, topplings)."""
    n, e, root = G
    deg = degrees(G)
    g = dict(g)
    count = Counter()
    todo = [v for v in g if g[v] >= deg[v]]
    while todo:
        v = todo.pop()
        if g[v] < deg[v]:
            continue
        g[v] -= deg[v]
        count[v] += 1
        for u, k in e[v].items():
            if u != root:
                g[u] += k
                if g[u] >= deg[u]:
                    todo.append(u)
        if g[v] >= deg[v]:
            todo.append(v)
    return g, count


def recurrent(G):
    """The recurrent configurations: everything reached from the fullest stable one by adding grains."""
    deg = degrees(G)
    L = live(G)
    top = tuple(deg[v] - 1 for v in L)
    seen, todo = {top}, [top]
    while todo:
        x = todo.pop()
        for k in range(len(L)):
            y, _ = stabilize(G, {v: x[i] + (i == k) for i, v in enumerate(L)})
            y = tuple(y[v] for v in L)
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def stable_configs(G):
    deg = degrees(G)
    return product(*[range(deg[v]) for v in live(G)])


def burning(G, x):
    """Cori-Rossin Corollary 2.6: add beta = -Delta_root (e[j][root] grains at j) and stabilize."""
    _, e, root = G
    L = live(G)
    y, count = stabilize(G, {v: x[i] + e[v][root] for i, v in enumerate(L)})
    return tuple(y[v] for v in L) == tuple(x), all(count[v] == 1 for v in L)


def dhar_allowed(G, x):
    """Dhar's test, grains counted from 0: delete cells holding at least their neighbors left in T."""
    _, e, _ = G
    L = live(G)
    g = dict(zip(L, x))
    T = set(L)
    changed = True
    while changed:
        changed = False
        for v in list(T):
            if g[v] >= sum(k for u, k in e[v].items() if u in T):
                T.discard(v)
                changed = True
    return not T


def reduced_laplacian(G):
    _, e, _ = G
    deg = degrees(G)
    L = live(G)
    return sp.Matrix(len(L), len(L), lambda a, b: deg[L[a]] if a == b else -e[L[a]][L[b]])


def invariant_factors(M):
    if M.rows == 0:
        return []
    S = smith_normal_form(M, domain=ZZ)
    return sorted(abs(S[i, i]) for i in range(M.rows) if abs(S[i, i]) != 1)


# Castles: skyline c, cells (i, j) with 0 <= j < c[i]; row 0 is the bottom row.
def castles(max_cells):
    out = []
    def comp(n, prefix):
        if n == 0:
            if tuple(prefix) <= tuple(reversed(prefix)):
                out.append(tuple(prefix))
            return
        for k in range(1, n + 1):
            comp(n - k, prefix + [k])
    for n in range(1, max_cells + 1):
        comp(n, [])
    return out


def castle_cells(c):
    return [(i, j) for i, h in enumerate(c) for j in range(h)]


def castle_edges(c):
    cells = set(castle_cells(c))
    return [((i, j), nb) for (i, j) in sorted(cells) for nb in ((i + 1, j), (i, j + 1)) if nb in cells]


def castle_graph(c, model):
    """Sink model: the castle graph rooted at the bottom-left cell. Tide model: the bottom row merged into one root."""
    cells = castle_cells(c)
    if model == 'sink':
        idx = {v: k for k, v in enumerate(cells)}
        return graph_from_edges(len(cells), [(idx[u], idx[v]) for u, v in castle_edges(c)], idx[(0, 0)])
    upper = [v for v in cells if v[1] >= 1]
    idx = {v: k for k, v in enumerate(upper)}
    ground = len(upper)
    edges = []
    for u, v in castle_edges(c):
        if u[1] == 0 and v[1] == 0:
            continue                                   # a bottom-row edge is contracted
        a = ground if u[1] == 0 else idx[u]
        b = ground if v[1] == 0 else idx[v]
        edges.append((a, b))
    return graph_from_edges(len(upper) + 1, edges, ground)


def blocks(c):
    return {(i, j) for i in range(len(c) - 1) for j in range(min(c[i], c[i + 1]) - 1)}


def castle_dual(c, model):
    """The planar dual: one vertex per 2x2 block, one for the outer face (the root), one edge per castle edge.
    Returns the dual graph without loops and the list of loops. In the tide model the dual edges of the
    bottom-row edges are deleted (contracting an edge deletes its dual edge)."""
    B = sorted(blocks(c))
    bid = {b: k for k, b in enumerate(B)}
    outer = len(B)
    face = lambda b: bid.get(b, outer)
    edges, loops = [], []
    for (i, j), (k, l) in castle_edges(c):
        if l == j:                                     # horizontal edge (i, j)-(i+1, j): blocks below and above
            if model == 'tide' and j == 0:
                continue
            f, g = face((i, j - 1)) if j >= 1 else outer, face((i, j))
        else:                                          # vertical edge (i, j)-(i, j+1): blocks left and right
            f, g = face((i - 1, j)) if i >= 1 else outer, face((i, j))
        (loops if f == g else edges).append((f, g))
    return graph_from_edges(len(B) + 1, edges, outer), loops, outer


def block_matrix(c, model):
    B = sorted(blocks(c))
    return sp.Matrix(len(B), len(B), lambda a, b: (3 if model == 'tide' and B[a][1] == 0 else 4) if a == b else
                     -1 if abs(B[a][0] - B[b][0]) + abs(B[a][1] - B[b][1]) == 1 else 0)


def main():
    # [1] The 5-wheel: cycle 0..4, hub 5 the root.
    W5 = graph_from_edges(6, [(i, (i + 1) % 5) for i in range(5)] + [(i, 5) for i in range(5)], 5)
    R = recurrent(W5)
    zeros = Counter(x.count(0) for x in R)
    burn = {x for x in stable_configs(W5) if burning(W5, x)[0]}
    print('[1] 5-wheel: invariant factors', invariant_factors(reduced_laplacian(W5)),
          ' recurrent', len(R), ' by number of empty vertices', dict(sorted(zeros.items())),
          ' burning test selects the recurrent set:', burn == R)

    # [2] Complete graphs and parking functions.
    ok = all(invariant_factors(reduced_laplacian(graph_from_edges(n, [(a, b) for a in range(n) for b in range(a + 1, n)], n - 1)))
             == [n] * (n - 2) for n in range(3, 9))
    print('[2] K_n has invariant factors n repeated n - 2 times, n = 3..8:', ok)
    for n in range(1, 6):
        K = graph_from_edges(n + 1, [(a, b) for a in range(n + 1) for b in range(a + 1, n + 1)], n)
        R = recurrent(K)
        parking = {x for x in product(range(n), repeat=n)
                   if all(t <= i + 1 for i, t in enumerate(sorted(n - u for u in x)))}
        print(f'[2] K_{n + 1}: recurrent {len(R)} = (n+1)^(n-1) = {(n + 1) ** (n - 1)}:', len(R) == (n + 1) ** (n - 1),
              ' recurrent exactly when (n - u_1, ..., n - u_n) is a parking function:', R == parking)

    # [3] The burning test and Dhar's test on castles, both models.
    cs = castles(10)
    for model in ('sink', 'tide'):
        n_ok = once_ok = dhar_ok = det_ok = 0
        n_conf = 0
        for c in cs:
            G = castle_graph(c, model)
            R = recurrent(G)
            burn, once, allowed = set(), True, set()
            for x in stable_configs(G):
                n_conf += 1
                fixed, each_once = burning(G, x)
                if fixed:
                    burn.add(x)
                    once &= each_once
                if dhar_allowed(G, x):
                    allowed.add(x)
            n_ok += burn == R
            once_ok += once
            dhar_ok += allowed == R
            det_ok += len(R) == reduced_laplacian(G).det()
        print(f'[3] {model} model, {len(cs)} castles to 10 cells (mirror images removed), {n_conf} stable configurations:'
              f' burning test = recurrent on {n_ok}, every cell topples once on {once_ok},'
              f' Dhar-allowed = recurrent on {dhar_ok}, |recurrent| = det on {det_ok}')

    # [4] The identity from the degree configuration d: stab(eps), eps = 2d - stab(2d).
    for model in ('sink', 'tide'):
        same = fixes = 0
        for c in cs:
            G = castle_graph(c, model)
            L = live(G)
            deg = degrees(G)
            R = recurrent(G)
            s2d, _ = stabilize(G, {v: 2 * deg[v] for v in L})
            eps = {v: 2 * deg[v] - s2d[v] for v in L}
            e_cr, _ = stabilize(G, eps)
            s2m, _ = stabilize(G, {v: 2 * (deg[v] - 1) for v in L})
            e_rossin, _ = stabilize(G, {v: 2 * (deg[v] - 1) - s2m[v] for v in L})
            same += tuple(e_cr[v] for v in L) == tuple(e_rossin[v] for v in L) and tuple(e_cr[v] for v in L) in R
            fixes += all(tuple(stabilize(G, {v: x[i] + eps[v] for i, v in enumerate(L)})[0][v] for v in L) == x for x in R)
        print(f'[4] {model} model, {len(cs)} castles to 10 cells: stab(2d - stab(2d)) is recurrent and equals '
              f'stab(2m - stab(2m)) on {same}; adding eps fixes every recurrent configuration (Lemma 2.4) on {fixes}')

    # [5] The explicit planar dual against the cells, castles to 12 cells.
    cs12 = castles(12)
    for model in ('sink', 'tide'):
        loops_at_outer = lap_eq = snf_eq = 0
        for c in cs12:
            D, loops, outer = castle_dual(c, model)
            loops_at_outer += all(f == outer for f, _ in loops)
            lap_eq += reduced_laplacian(D) == block_matrix(c, model)
            snf_eq += invariant_factors(reduced_laplacian(D)) == invariant_factors(reduced_laplacian(castle_graph(c, model)))
        print(f'[5] {model} model, {len(cs12)} castles to 12 cells: every dual loop at the outer face on {loops_at_outer},'
              f' dual reduced Laplacian = block matrix on {lap_eq}, dual group = cell group on {snf_eq}')
    nb = sum(1 for c in cs12 for e in castle_edges(c)
             if not any(set(e) <= {(i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)} for (i, j) in blocks(c)))
    nl = sum(len(castle_dual(c, 'sink')[1]) for c in cs12)
    print(f'[5] sink model: castle edges on no 2x2 block {nb}, dual loops {nl}, equal: {nb == nl}')

    # [6] The smallest orders of nontrivial castle groups.
    for model in ('sink', 'tide'):
        orders = Counter(reduced_laplacian(castle_graph(c, model)).det() for c in cs12)
        print(f'[6] {model} model, castles to 12 cells: smallest orders', sorted(orders)[:4], ' order 2 occurs:', 2 in orders)


if __name__ == '__main__':
    main()
