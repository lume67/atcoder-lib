# https://github.com/lume67/atcoder-lib/blob/main/graph/dfs.py
def dfs_order(graph, s, visited):
    """再帰なしの DFS。s から行ける頂点に visited の印を付け、(行きがけ順, 帰りがけ順, 親) を返す（親が無ければ -1）"""
    pre = []
    post = []
    parent = [-1] * len(graph)
    stack = [(s, False)]
    while stack:
        v, is_exit = stack.pop()
        if is_exit:
            post.append(v)
            continue
        if visited[v]:
            continue
        visited[v] = True
        pre.append(v)
        stack.append((v, True))
        for nv in reversed(graph[v]):
            if not visited[nv]:
                parent[nv] = v
                stack.append((nv, False))
    return pre, post, parent
