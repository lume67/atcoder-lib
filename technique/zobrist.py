# https://github.com/lume67/atcoder-lib/blob/main/technique/zobrist.py
from random import randrange
from collections import defaultdict

MOD = (1 << 61) - 1
H = defaultdict(lambda: randrange(1, MOD))  # 値 → ランダムな数（はじめて使うときに決まる）


def prefix_set_hash(a):
    """h[i] = a[:i] に出てくる値の集合（同じ値は 1 個と数える）のハッシュ"""
    h = [0] * (len(a) + 1)
    seen = set()
    for i, x in enumerate(a):
        h[i + 1] = h[i]
        if x not in seen:
            seen.add(x)
            h[i + 1] ^= H[x]
    return h


def prefix_multiset_hash(a):
    """h[i] = a[:i] の多重集合（個数も見る）のハッシュ。a[l:r] は (h[r] - h[l]) % MOD"""
    h = [0] * (len(a) + 1)
    for i, x in enumerate(a):
        h[i + 1] = (h[i] + H[x]) % MOD
    return h
