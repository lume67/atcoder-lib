# https://github.com/lume67/atcoder-lib/blob/main/data-structure/disjoint_sparse_table.py
class DisjointSparseTable:
    """値が変わらない配列で、区間の op（結合法則だけでよい。和・積など）を O(1) で答える"""

    def __init__(self, a, op):
        self.op = op
        a = list(a)
        n = len(a)
        # t[k][i]：長さ 2^k のブロックの真ん中 m から、i までをまとめた値
        #   i < m なら a[i] から a[m-1] まで、i >= m なら a[m] から a[i] まで
        # k = 1 のブロック（長さ 2）は a そのものと同じなので、t[0] と t[1] は a
        self.t = [a, a]
        for k in range(2, max(n - 1, 0).bit_length() + 1):
            half = 1 << (k - 1)
            row = a[:]
            for m in range(half, n, 2 * half):
                # 真ん中から左へ
                for i in range(m - 2, m - half - 1, -1):
                    row[i] = op(a[i], row[i + 1])
                # 真ん中から右へ
                for i in range(m + 1, min(m + half, n)):
                    row[i] = op(row[i - 1], a[i])
            self.t.append(row)

    def prod(self, l, r):
        """a[l] から a[r-1] までの op（l < r にすること）"""
        r -= 1
        if l == r:
            return self.t[0][l]
        row = self.t[(l ^ r).bit_length()]
        return self.op(row[l], row[r])
