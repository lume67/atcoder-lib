# https://github.com/lume67/atcoder-lib/blob/main/math/matrix.py
def mat_mul(A, B, mod=998244353):
    """行列の積 A × B（各要素は mod で割った余り）"""
    n, m, l = len(A), len(B), len(B[0])
    C = [[0] * l for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(m):
            a = Ai[k]
            if a == 0:
                continue
            Bk = B[k]
            for j in range(l):
                Ci[j] = (Ci[j] + a * Bk[j]) % mod
    return C

def mat_pow(A, K, mod=998244353):
    """正方行列 A の K 乗（K = 0 なら単位行列）"""
    n = len(A)
    R = [[int(i == j) % mod for j in range(n)] for i in range(n)]
    while K:
        if K & 1:
            R = mat_mul(R, A, mod)
        A = mat_mul(A, A, mod)
        K >>= 1
    return R
