# https://github.com/lume67/atcoder-lib/blob/main/data-structure/weighted_union_find.py
class WeightedUnionFind:
    """「w[y] - w[x] = d」をまとめていき、矛盾の判定と差の計算をする"""

    def __init__(self, n):
        self.par = [-1] * n   # 負の値は「根で、サイズが -値」
        self.w = [0] * n      # w[x] - w[親]

    def find(self, x):
        """x の根。途中の頂点を根に直接つなぎ直す"""
        path = []
        while self.par[x] >= 0:
            path.append(x)
            x = self.par[x]
        for v in reversed(path):
            p = self.par[v]
            if p != x:
                self.w[v] += self.w[p]
                self.par[v] = x
        return x

    def weight(self, x):
        """w[x] - w[根]"""
        self.find(x)
        return self.w[x]

    def union(self, x, y, d):
        """w[y] - w[x] = d を足す。前の条件と矛盾するなら False"""
        rx = self.find(x)
        ry = self.find(y)
        d += self.w[x] - self.w[y]   # w[ry] - w[rx]
        if rx == ry:
            return d == 0
        if self.par[rx] > self.par[ry]:
            rx, ry = ry, rx
            d = -d
        self.par[rx] += self.par[ry]
        self.par[ry] = rx
        self.w[ry] = d
        return True

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def diff(self, x, y):
        """w[y] - w[x]。つながっていなければ None"""
        if self.find(x) != self.find(y):
            return None
        return self.w[y] - self.w[x]

    def size(self, x):
        return -self.par[self.find(x)]
