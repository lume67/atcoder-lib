# https://github.com/lume67/atcoder-lib/blob/main/graph/bfs_graph.py
from collections import deque

def bfs_graph(graph, s):
    """graph[v] = v から行ける頂点のリスト。s からの最短距離（辺の数）のリスト（行けない頂点は -1）"""
    dist = [-1] * len(graph)
    dist[s] = 0
    q = deque([s])
    while q:
        v = q.popleft()
        for nv in graph[v]:
            if dist[nv] == -1:
                dist[nv] = dist[v] + 1
                q.append(nv)
    return dist
