# https://github.com/lume67/atcoder-lib/blob/main/graph/tree_diameter.py
def tree_dist(graph, s):
    """木の頂点 s から各頂点までの距離（辺の数）のリスト"""
    dist = [-1] * len(graph)
    dist[s] = 0
    order = [s]
    for v in order:
        for nv in graph[v]:
            if dist[nv] == -1:
                dist[nv] = dist[v] + 1
                order.append(nv)
    return dist

def tree_diameter(graph):
    """木の直径。(長さ, 端 a, 端 b) を返す。長さは辺の数"""
    d = tree_dist(graph, 0)
    a = d.index(max(d))
    d = tree_dist(graph, a)
    b = d.index(max(d))
    return d[b], a, b
