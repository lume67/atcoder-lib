# https://github.com/lume67/atcoder-lib/blob/main/data-structure/mo.py
def mo_order(n, L, R):
    """Mo's algorithm で質問を答える順番（質問の番号のリスト）。i 番目の質問は区間 [L[i], R[i])、0 <= L[i] <= R[i] <= n"""
    q = len(L)
    B = max(1, int(n / max(1, q) ** 0.5))     # ブロックの大きさ N / √Q
    keys = [0] * q
    for i in range(q):
        b = L[i] // B
        r = R[i] if b % 2 == 0 else n - R[i]  # 奇数番目のブロックは右端を大きい順に
        keys[i] = (b * (n + 1) + r) * q + i   # (ブロック, 右端, 番号) を 1 つの整数にする
    keys.sort()
    return [k % q for k in keys]
