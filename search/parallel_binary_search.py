# https://github.com/lume67/atcoder-lib/blob/main/search/parallel_binary_search.py
def parallel_binary_search(m, q, init, apply, check):
    """操作 0..m-1 を順に行うとき、質問 j ごとに check が初めて True になる「行った操作の数」k（0..m）。ならなければ m + 1"""
    ok = [m + 1] * q   # ここまで行えば True（m + 1 は「最後まで True にならない」の番兵）
    ng = [-1] * q      # ここまででは False
    while True:
        # まだ終わっていない質問を、mid の小さい順に並べる（mid と番号を 1 つの整数にしてソート）
        keys = []
        for j in range(q):
            if ok[j] - ng[j] > 1:
                keys.append((ok[j] + ng[j]) // 2 * q + j)
        if not keys:
            return ok
        keys.sort()
        # 操作を最初からやり直しながら、mid に来た質問を調べる
        st = init()
        k = 0                      # いま行った操作の数
        for key in keys:
            mid, j = divmod(key, q)
            while k < mid:
                apply(st, k)
                k += 1
            if check(st, j):
                ok[j] = mid
            else:
                ng[j] = mid
