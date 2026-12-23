# https://github.com/lume67/atcoder-lib/blob/main/graph/dijkstra.py
from heapq import heappush, heappop
INF = 1 << 60

def dijkstra(graph, s):
    """graph[v] = [(行き先, 重み), ...]。s からの最短距離のリスト（行けない頂点は INF）"""
    dist = [INF] * len(graph)
    dist[s] = 0
    q = [(0, s)]
    while q:
        d, v = heappop(q)
        if d > dist[v]:
            continue
        for nv, w in graph[v]:
            nd = d + w
            if nd < dist[nv]:
                dist[nv] = nd
                heappush(q, (nd, nv))
    return dist

def dijkstra_prev(graph, s):
    """dijkstra と同じ距離 dist と、最短経路で 1 つ前の頂点 prev（無ければ -1）"""
    dist = [INF] * len(graph)
    prev = [-1] * len(graph)
    dist[s] = 0
    q = [(0, s)]
    while q:
        d, v = heappop(q)
        if d > dist[v]:
            continue
        for nv, w in graph[v]:
            nd = d + w
            if nd < dist[nv]:
                dist[nv] = nd
                prev[nv] = v
                heappush(q, (nd, nv))
    return dist, prev

def get_path(prev, t):
    """始点から t までの頂点のリスト（t に行けることを確かめてから呼ぶ）"""
    path = []
    while t != -1:
        path.append(t)
        t = prev[t]
    return path[::-1]
