# https://github.com/lume67/atcoder-lib/blob/main/data-structure/li_chao_tree.py
from bisect import bisect_left


class LiChaoTree:
    """x の候補 xs を先に渡す。直線 y = a*x + b を足し、x での最小値を O(log N) で答える"""

    def __init__(self, xs):
        xs = sorted(set(xs))
        self.m = len(xs)
        n = 1
        while n < len(xs):
            n *= 2
        self.n = n
        self.xs = xs + [xs[-1]] * (n - len(xs))   # 2 のべき乗の長さにそろえる
        self.line = [-1] * (2 * n)                 # 節に置いた直線の番号（-1 = なし）
        self.a = []
        self.b = []

    def add_line(self, a, b):
        """直線 y = a*x + b を足す"""
        i = len(self.a)
        self.a.append(a)
        self.b.append(b)
        A, B, xs, line = self.a, self.b, self.xs, self.line
        k, l, r = 1, 0, self.n          # 節 k は xs[l:r] を受け持つ
        while True:
            j = line[k]
            if j == -1:
                line[k] = i
                return
            m = (l + r) // 2
            x = xs[m]
            if A[i] * x + B[i] < A[j] * x + B[j]:
                line[k] = i             # 真ん中で小さいほうを節に残す
                i, j = j, i
            if r - l == 1:
                return
            x = xs[l]
            if A[i] * x + B[i] < A[j] * x + B[j]:
                k, r = 2 * k, m         # 負けた直線が左端で勝つなら左へ
                continue
            x = xs[r - 1]
            if A[i] * x + B[i] < A[j] * x + B[j]:
                k, l = 2 * k + 1, m     # 右端で勝つなら右へ
                continue
            return

    def get(self, x):
        """x での最小値（x は xs の中の値）。直線が無ければ float('inf')"""
        A, B, line = self.a, self.b, self.line
        k = bisect_left(self.xs, x, 0, self.m) + self.n
        res = float("inf")
        while k:
            j = line[k]
            if j != -1:
                v = A[j] * x + B[j]
                if v < res:
                    res = v
            k >>= 1
        return res
