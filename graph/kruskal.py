# https://github.com/lume67/atcoder-lib/blob/main/graph/kruskal.py
from atcoder.dsu import DSU
def kruskal(n, edges):
    """edges = [(a, b, w), ...]。最小全域木の (重みの合計, 使った辺のリスト) を返す"""
    uf = DSU(n)
    total = 0
    used = []
    for a, b, w in sorted(edges, key=lambda e: e[2]):
        if not uf.same(a, b):
            uf.merge(a, b)
            total += w
            used.append((a, b, w))
    return total, used
