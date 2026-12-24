# https://github.com/lume67/atcoder-lib/blob/main/data-structure/sparse_table.py
class SparseTable:
    """値が変わらない配列で、区間の min（max・gcd でもよい）を O(1) で答える"""

    def __init__(self, a, op=min):
        self.op = op
        self.t = [list(a)]        # t[k][i] = a[i] から 2^k 個の op
        n = len(a)
        k = 1
        while 2 * k <= n:
            p = self.t[-1]
            self.t.append([op(p[i], p[i + k]) for i in range(n - 2 * k + 1)])
            k *= 2

    def prod(self, l, r):
        """a[l] から a[r-1] までの op（l < r にすること）"""
        k = (r - l).bit_length() - 1
        row = self.t[k]
        return self.op(row[l], row[r - (1 << k)])
