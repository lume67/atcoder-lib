# https://github.com/lume67/atcoder-lib/blob/main/dp/rerooting.py
def rerooting(g, e, merge, up):
    """全方位木 DP。g[v] = [(u, w), ...]。ans[v] = v の隣の頂点全部から来る値を merge したもの"""
    n = len(g)
    parent = [-1] * n
    pw = [0] * n            # 親との辺の重み
    order = [0]
    for v in order:
        for u, w in g[v]:
            if u != parent[v]:
                parent[u] = v
                pw[u] = w
                order.append(u)
    # 1. 葉から根へ：sub[v] = v の子から来る値をまとめたもの、down[v] = v の側から親へ渡す値
    sub = [e] * n
    down = [e] * n
    for v in reversed(order):
        p = parent[v]
        if p != -1:
            down[v] = up(sub[v], v, pw[v])
            sub[p] = merge(sub[p], down[v])
    # 2. 根から葉へ：top[v] = 親の側から v へ来る値
    top = [e] * n
    ans = [e] * n
    for v in order:
        ch = [u for u, w in g[v] if u != parent[v]]
        k = len(ch)
        # 左からの累積（先頭に親の側の値を入れておく）と、右からの累積
        left = [e] * (k + 1)
        left[0] = top[v]
        for i in range(k):
            left[i + 1] = merge(left[i], down[ch[i]])
        right = [e] * (k + 1)
        for i in range(k - 1, -1, -1):
            right[i] = merge(down[ch[i]], right[i + 1])
        ans[v] = left[k]
        for i in range(k):
            c = ch[i]
            top[c] = up(merge(left[i], right[i + 1]), v, pw[c])   # c を除いた残りを、c から見る
    return ans
