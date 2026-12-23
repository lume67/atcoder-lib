# https://github.com/lume67/atcoder-lib/blob/main/graph/warshall_floyd.py
INF = 1 << 60

def warshall_floyd(d):
    """d[i][j] = i から j への辺の重み（無ければ INF、d[i][i] = 0）を、最短距離に書き換える"""
    n = len(d)
    for k in range(n):
        dk = d[k]
        for i in range(n):
            di = d[i]
            dik = di[k]
            if dik == INF:
                continue
            for j in range(n):
                if dik + dk[j] < di[j]:
                    di[j] = dik + dk[j]
    return d
