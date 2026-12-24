# https://github.com/lume67/atcoder-lib/blob/main/string/rolling_hash.py
from random import randrange
MOD = (1 << 61) - 1
BASE = randrange(1 << 40, MOD - 1)

class RollingHash:
    def __init__(self, s):
        """s は文字列か整数のリスト"""
        if isinstance(s, str):
            s = [ord(c) for c in s]
        n = len(s)
        h = [0] * (n + 1)
        pw = [1] * (n + 1)
        for i in range(n):
            h[i + 1] = (h[i] * BASE + s[i]) % MOD
            pw[i + 1] = pw[i] * BASE % MOD
        self.h = h
        self.pw = pw

    def get(self, l, r):
        """s[l:r] のハッシュ値"""
        return (self.h[r] - self.h[l] * self.pw[r - l]) % MOD
