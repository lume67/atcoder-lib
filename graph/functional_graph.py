# https://github.com/lume67/atcoder-lib/blob/main/graph/functional_graph.py
def walk(nxt, s):
    """s から進んだ順の頂点 path と、サイクルに入るまでの長さ mu、周期 lam。path は mu + lam 個"""
    pos = [-1] * len(nxt)
    path = []
    v = s
    while pos[v] == -1:
        pos[v] = len(path)
        path.append(v)
        v = nxt[v]
    mu = pos[v]
    return path, mu, len(path) - mu

def kth(nxt, s, K):
    """s から K 回進んだ先"""
    path, mu, lam = walk(nxt, s)
    if K < mu:
        return path[K]
    return path[mu + (K - mu) % lam]

def cycles(nxt):
    """全部のサイクルのリスト。1 つのサイクルは、進む順に並べた頂点のリスト"""
    n = len(nxt)
    state = [0] * n  # 0: まだ, 1: 今たどっている途中, 2: 調べ終わった
    res = []
    for s in range(n):
        if state[s]:
            continue
        path = []
        v = s
        while state[v] == 0:
            state[v] = 1
            path.append(v)
            v = nxt[v]
        if state[v] == 1:
            res.append(path[path.index(v):])
        for u in path:
            state[u] = 2
    return res
