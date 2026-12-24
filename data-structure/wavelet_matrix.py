# https://github.com/lume67/atcoder-lib/blob/main/data-structure/wavelet_matrix.py
from bisect import bisect_left


class WaveletMatrix:
    """値が変わらない配列で、区間の k 番目に小さい値・x 未満の個数を O(log N) で答える"""

    def __init__(self, a):
        self.xs = xs = sorted(set(a))          # 中で座標圧縮する
        idx = {x: i for i, x in enumerate(xs)}
        cur = [idx[x] for x in a]
        n = len(cur)
        lg = max(1, len(xs).bit_length())
        # 段ごとに (bv, nz, bit)。上の bit の段から順に並ぶ
        # bv[j] = (前から 32j 個のうち bit が 1 の個数) << 32 | (32j から 32 個の bit)
        # nz = その段で bit が 0 の個数（次の段では 0 が前、1 が後ろに並ぶ）
        self.lv = []
        for k in range(lg - 1, -1, -1):
            bv = [0] * ((n >> 5) + 1)
            zeros = []
            ones = []
            w = 0
            c = 0
            for i in range(n):
                v = cur[i]
                if v >> k & 1:
                    ones.append(v)
                    w |= 1 << (i & 31)
                else:
                    zeros.append(v)
                if i & 31 == 31:
                    bv[i >> 5] = c << 32 | w
                    c += w.bit_count()
                    w = 0
            bv[n >> 5] = c << 32 | w
            self.lv.append((bv, len(zeros), 1 << k))
            cur = zeros + ones

    # 前から i 個のうち bit が 0 の個数は、x = bv[i >> 5] として
    # i - (x >> 32) - (x & ((1 << (i & 31)) - 1)).bit_count()

    def kth_smallest(self, l, r, k):
        """a[l:r] で小さいほうから k 番目（0 始まり）の値。0 <= k < r - l にすること"""
        res = 0
        for bv, nz, bit in self.lv:
            x = bv[l >> 5]
            zl = l - (x >> 32) - (x & ((1 << (l & 31)) - 1)).bit_count()
            x = bv[r >> 5]
            zr = r - (x >> 32) - (x & ((1 << (r & 31)) - 1)).bit_count()
            if k < zr - zl:                    # k 番目は 0 のほうにある
                l = zl
                r = zr
            else:                              # 1 のほうへ
                k -= zr - zl
                res |= bit
                l += nz - zl
                r += nz - zr
        return self.xs[res]

    def count_less(self, l, r, x):
        """a[l:r] のうち、x 未満の個数"""
        t = bisect_left(self.xs, x)            # x を圧縮した値（x 未満の値の種類数）
        res = 0
        for bv, nz, bit in self.lv:
            x = bv[l >> 5]
            zl = l - (x >> 32) - (x & ((1 << (l & 31)) - 1)).bit_count()
            x = bv[r >> 5]
            zr = r - (x >> 32) - (x & ((1 << (r & 31)) - 1)).bit_count()
            if t & bit:                        # この bit が 0 のものは全部 t より小さい
                res += zr - zl
                l += nz - zl
                r += nz - zr
            else:
                l = zl
                r = zr
        return res

    def range_freq(self, l, r, lo, hi):
        """a[l:r] のうち、lo 以上 hi 未満の個数"""
        if lo >= hi:
            return 0
        return self.count_less(l, r, hi) - self.count_less(l, r, lo)
