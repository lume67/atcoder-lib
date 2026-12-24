# https://github.com/lume67/atcoder-lib/blob/main/graph/lca.py
class LCA:
    """木の 2 頂点の一番近い共通の祖先を、前計算 O(N log N)・1 回 O(log N) で求める"""

    def __init__(self, graph, root=0):
        n = len(graph)
        parent = [-1] * n
        depth = [0] * n
        order = [root]
        for v in order:
            for nv in graph[v]:
                if nv != parent[v]:
                    parent[nv] = v
                    depth[nv] = depth[v] + 1
                    order.append(nv)
        self.parent = parent[:]
        self.depth = depth
        self.order = order
        parent[root] = root
        self.LOG = max(1, (n - 1).bit_length())
        self.up = [parent]
        for k in range(self.LOG - 1):
            p = self.up[k]
            self.up.append([p[p[v]] for v in range(n)])

    def jump(self, v, k):
        """v から k 個上の祖先（根より上なら -1）"""
        if k > self.depth[v]:
            return -1
        i = 0
        while k:
            if k & 1:
                v = self.up[i][v]
            k >>= 1
            i += 1
        return v

    def lca(self, u, v):
        """u と v の一番近い共通の祖先"""
        if self.depth[u] < self.depth[v]:
            u, v = v, u
        u = self.jump(u, self.depth[u] - self.depth[v])
        if u == v:
            return u
        for k in range(self.LOG - 1, -1, -1):
            pu = self.up[k][u]
            pv = self.up[k][v]
            if pu != pv:
                u, v = pu, pv
        return self.up[0][u]

    def dist(self, u, v):
        """u と v の距離（辺の数）"""
        return self.depth[u] + self.depth[v] - 2 * self.depth[self.lca(u, v)]
