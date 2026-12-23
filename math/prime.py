# https://github.com/lume67/atcoder-lib/blob/main/math/prime.py
def is_prime(n):
    """n が素数なら True"""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def factorize(n):
    """素因数分解。[(素数, 個数), ...] を返す。例：12 → [(2, 2), (3, 1)]"""
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            result.append((p, e))
        p += 1
    if n > 1:
        result.append((n, 1))
    return result

def divisors(n):
    """約数を小さい順に返す。例：12 → [1, 2, 3, 4, 6, 12]"""
    small = []
    large = []
    i = 1
    while i * i <= n:
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
        i += 1
    return small + large[::-1]

def sieve(n):
    """エラトステネスの篩。is_prime[i] = i が素数か（長さ n+1）"""
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    if n >= 1:
        is_prime[1] = False
    i = 2
    while i * i <= n:
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False
        i += 1
    return is_prime
