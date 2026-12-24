# https://github.com/lume67/atcoder-lib/blob/main/math/miller_rabin.py
from math import gcd

_SMALL = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
_BASES = [2, 325, 9375, 28178, 450775, 9780504, 1795265022]   # n < 2^64 ならこの 7 つで確実


def is_prime_mr(n):
    """n が素数なら True（ミラー・ラビン。n < 2^64 なら確実）"""
    if n < 2:
        return False
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _find_factor(n):
    """合成数 n（奇数）の 1 より大きく n より小さい約数を 1 つ返す（ポラード・ロー法）"""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r *= 2
        if g == n:              # まとめすぎて n になったら 1 歩ずつやり直す
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1                  # うまくいかなければ式を変える


def factorize_rho(n):
    """素因数分解。[(素数, 個数), ...] を小さい順に返す。例：12 → [(2, 2), (3, 1)]"""
    cnt = {}
    for p in _SMALL:
        while n % p == 0:
            n //= p
            cnt[p] = cnt.get(p, 0) + 1
    stack = [n] if n > 1 else []
    while stack:
        m = stack.pop()
        if is_prime_mr(m):
            cnt[m] = cnt.get(m, 0) + 1
        else:
            d = _find_factor(m)
            stack.append(d)
            stack.append(m // d)
    return sorted(cnt.items())
