# https://github.com/lume67/atcoder-lib/blob/main/graph/hld.py
class HLD:
    """HL 分解。頂点 v に番号 idx[v] を付け、木のパスを O(log N) 個の区間 [l, r) に分ける"""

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
        size = [1] * n
        heavy = [-1] * n            # heavy[v] = 部分木が一番大きい子
        for v in reversed(order):
            p = parent[v]
            if p != -1:
                size[p] += size[v]
                if heavy[p] == -1 or size[v] > size[heavy[p]]:
                    heavy[p] = v
        idx = [0] * n
        head = [0] * n              # head[v] = v を含む heavy な道の一番上
        head[root] = root
        stack = [root]
        t = 0
        while stack:
            v = stack.pop()
            idx[v] = t
            t += 1
            for nv in graph[v]:
                if nv != parent[v] and nv != heavy[v]:
                    head[nv] = nv
                    stack.append(nv)
            h = heavy[v]
            if h != -1:             # heavy な子を最後に積む → 次に番号が付く
                head[h] = head[v]
                stack.append(h)
        self.parent = parent
        self.depth = depth
        self.size = size
        self.heavy = heavy
        self.head = head
        self.idx = idx

    def lca(self, u, v):
        """u と v の一番近い共通の祖先"""
        head, idx, parent = self.head, self.idx, self.parent
        while head[u] != head[v]:
            if idx[head[u]] > idx[head[v]]:
                u = parent[head[u]]
            else:
                v = parent[head[v]]
        return u if self.depth[u] < self.depth[v] else v

    def path(self, u, v, edge=False):
        """u-v のパス上の頂点の番号を区間 [l, r) のリストで返す。edge=True なら LCA を除く（辺の値を子に置くとき）"""
        head, idx, parent = self.head, self.idx, self.parent
        res = []
        while head[u] != head[v]:
            if idx[head[u]] < idx[head[v]]:
                u, v = v, u
            res.append((idx[head[u]], idx[u] + 1))
            u = parent[head[u]]
        if idx[u] > idx[v]:
            u, v = v, u
        l = idx[u] + 1 if edge else idx[u]
        if l <= idx[v]:
            res.append((l, idx[v] + 1))
        return res

    def subtree(self, v):
        """v の部分木の頂点の番号の区間 [l, r)"""
        return self.idx[v], self.idx[v] + self.size[v]
