# https://github.com/lume67/atcoder-lib/blob/main/graph/zero_one_bfs.py
from collections import deque
INF = 1 << 60

def zero_one_bfs(graph, s):
    """graph[v] = [(行き先, 重み 0 か 1), ...]。s からの最短距離のリスト（行けない頂点は INF）"""
    dist = [INF] * len(graph)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        d = dist[v]
        for nv, w in graph[v]:
            nd = d + w
            if nd < dist[nv]:
                dist[nv] = nd
                if w == 0:
                    q.appendleft(nv)
                else:
                    q.append(nv)
    return dist
