# https://github.com/lume67/atcoder-lib/blob/main/math/comb.py
def make_comb(n_max, mod=998244353):
    """階乗と逆元を n_max まで前計算して、comb(n, r) = nCr % mod を返す関数を作る（r < 0 や r > n なら 0）"""
    fact = [1] * (n_max + 1)
    for i in range(1, n_max + 1):
        fact[i] = fact[i - 1] * i % mod
    inv_fact = [1] * (n_max + 1)
    inv_fact[n_max] = pow(fact[n_max], -1, mod)
    for i in range(n_max, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % mod

    def comb(n, r):
        if r < 0 or r > n:
            return 0
        return fact[n] * inv_fact[r] % mod * inv_fact[n - r] % mod
    return comb
