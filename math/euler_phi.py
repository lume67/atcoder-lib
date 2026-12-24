# https://github.com/lume67/atcoder-lib/blob/main/math/euler_phi.py
def euler_phi(n):
    """φ(n)：1〜n のうち n と互いに素な数の個数。例：12 → 4"""
    res = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            res -= res // p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        res -= res // n
    return res

def phi_table(n):
    """phi[i] = φ(i) のリスト（0 <= i <= n。phi[0] = 0）"""
    phi = list(range(n + 1))
    for p in range(2, n + 1):
        if phi[p] == p:
            for j in range(p, n + 1, p):
                phi[j] -= phi[j] // p
    return phi
