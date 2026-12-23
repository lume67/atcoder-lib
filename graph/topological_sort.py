# https://github.com/lume67/atcoder-lib/blob/main/graph/topological_sort.py
def topological_sort(n, g):
    """g[v] = v から出る矢印の行き先。並べた順のリストを返す。閉路があれば None"""
    indeg = [0] * n
    for v in range(n):
        for u in g[v]:
            indeg[u] += 1
    order = [v for v in range(n) if indeg[v] == 0]
    for v in order:
        for u in g[v]:
            indeg[u] -= 1
            if indeg[u] == 0:
                order.append(u)
    if len(order) < n:
        return None
    return order
