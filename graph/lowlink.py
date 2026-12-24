# https://github.com/lume67/atcoder-lib/blob/main/graph/lowlink.py
def lowlink(n, edges):
    """edges = [(a, b), ...]（無向）。(橋の辺番号のリスト, 関節点のリスト, pieces) を返す。pieces[v] = v を消すと v のいた連結成分がいくつに分かれるか"""
    g = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        g[a].append((b, i))
        g[b].append((a, i))
    ord_ = [-1] * n     # DFS で何番目に来たか
    low = [0] * n       # 子孫から裏道（木に使わない辺）を 1 本まで使って行ける、一番小さい ord
    par = [-1] * n      # DFS 木の親
    pe = [-1] * n       # 親から来た辺の番号
    it = [0] * n        # g[v] の何番目まで見たか
    pieces = [0] * n
    bridges = []
    t = 0
    for r in range(n):
        if ord_[r] != -1:
            continue
        ord_[r] = low[r] = t
        t += 1
        stack = [r]
        while stack:
            v = stack[-1]
            if it[v] < len(g[v]):
                u, i = g[v][it[v]]
                it[v] += 1
                if i == pe[v]:          # 来た辺そのものは戻らない（多重辺は番号で区別）
                    continue
                if ord_[u] == -1:       # 初めて来た：木の辺
                    ord_[u] = low[u] = t
                    t += 1
                    par[u] = v
                    pe[u] = i
                    stack.append(u)
                elif ord_[u] < low[v]:  # もう来た頂点への裏道
                    low[v] = ord_[u]
            else:                       # v の先を全部見終わった
                stack.pop()
                p = par[v]
                if p != -1:
                    if low[v] < low[p]:
                        low[p] = low[v]
                    if low[v] >= ord_[p]:
                        pieces[p] += 1  # v の部分木は p を消すと切り離される
                    if low[v] > ord_[p]:
                        bridges.append(pe[v])
    for v in range(n):
        if par[v] != -1:
            pieces[v] += 1              # 根でなければ、親の側も 1 つ残る
    arts = [v for v in range(n) if pieces[v] >= 2]
    bridges.sort()
    return bridges, arts, pieces
