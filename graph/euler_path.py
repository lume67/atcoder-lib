# https://github.com/lume67/atcoder-lib/blob/main/graph/euler_path.py
def euler_path(n, edges, directed=False):
    """edges = [(a, b), ...]。全部の辺をちょうど 1 回ずつ通る道の頂点のリスト（長さ M + 1）。無ければ None"""
    m = len(edges)
    g = [[] for _ in range(n)]
    diff = [0] * n                      # 有向：出次数 - 入次数、無向：次数
    for i, (a, b) in enumerate(edges):
        g[a].append((b, i))
        if directed:
            diff[a] += 1
            diff[b] -= 1
        else:
            g[b].append((a, i))
            diff[a] += 1
            diff[b] += 1
    if m == 0:
        return [0]
    s = edges[0][0]                     # 始点：条件に合う頂点が無ければ、辺のある頂点から
    if directed:
        if any(d < -1 or d > 1 for d in diff) or diff.count(1) > 1:
            return None
        for v in range(n):
            if diff[v] == 1:
                s = v
    else:
        odd = [v for v in range(n) if diff[v] % 2 == 1]
        if len(odd) > 2:
            return None
        if odd:
            s = odd[0]
    used = [False] * m
    stack = [s]
    path = []
    while stack:
        v = stack[-1]
        while g[v] and used[g[v][-1][1]]:
            g[v].pop()                  # もう通った辺は捨てる
        if g[v]:
            u, i = g[v].pop()
            used[i] = True
            stack.append(u)
        else:                           # 行き止まり：道に加えて戻る
            path.append(stack.pop())
    if len(path) != m + 1:              # 通れなかった辺がある（つながっていない）
        return None
    return path[::-1]
