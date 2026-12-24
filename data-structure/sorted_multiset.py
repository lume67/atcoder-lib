# https://github.com/lume67/atcoder-lib/blob/main/data-structure/sorted_multiset.py
from bisect import bisect_left, bisect_right


class SortedMultiset:
    """小さい順に並べたまま持つ多重集合（同じ値も入る）。1 回の操作はだいたい O(√N)"""

    def __init__(self, a=(), B=1000):
        a = sorted(a)
        self.B = B                # 箱の大きさの目安。箱が 2B を超えたら半分に割る
        self.n = len(a)
        self.bk = [a[i:i + B] for i in range(0, len(a), B)]  # 箱の列。どの箱も小さい順
        self.mx = [b[-1] for b in self.bk]                   # 各箱の最大値

    def __len__(self):
        return self.n

    def __iter__(self):
        for b in self.bk:
            yield from b

    def __repr__(self):
        return "SortedMultiset(" + str(list(self)) + ")"

    def add(self, x):
        """x を 1 個入れる"""
        if self.n == 0:
            self.bk = [[x]]
            self.mx = [x]
            self.n = 1
            return
        i = bisect_left(self.mx, x)
        if i == len(self.bk):
            i -= 1
        b = self.bk[i]
        b.insert(bisect_right(b, x), x)
        self.mx[i] = b[-1]
        self.n += 1
        if len(b) > 2 * self.B:
            h = len(b) >> 1
            self.bk.insert(i + 1, b[h:])
            del b[h:]
            self.mx.insert(i, b[-1])

    def _remove_at(self, i, j):
        b = self.bk[i]
        x = b.pop(j)
        self.n -= 1
        if b:
            self.mx[i] = b[-1]
        else:
            del self.bk[i]
            del self.mx[i]
        return x

    def discard(self, x):
        """x を 1 個消す。無ければ何もせず False"""
        i = bisect_left(self.mx, x)
        if i == len(self.bk):
            return False
        b = self.bk[i]
        j = bisect_left(b, x)
        if b[j] != x:
            return False
        self._remove_at(i, j)
        return True

    def __contains__(self, x):
        i = bisect_left(self.mx, x)
        if i == len(self.bk):
            return False
        b = self.bk[i]
        return b[bisect_left(b, x)] == x

    def index(self, x):
        """x 未満の個数"""
        i = bisect_left(self.mx, x)
        c = sum(map(len, self.bk[:i]))
        if i < len(self.bk):
            c += bisect_left(self.bk[i], x)
        return c

    def index_right(self, x):
        """x 以下の個数"""
        i = bisect_right(self.mx, x)
        c = sum(map(len, self.bk[:i]))
        if i < len(self.bk):
            c += bisect_right(self.bk[i], x)
        return c

    def count(self, x):
        """x の個数"""
        return self.index_right(x) - self.index(x)

    def _locate(self, k):
        if k < 0:
            k += self.n
        if k < 0 or k >= self.n:
            raise IndexError("SortedMultiset index out of range")
        if k < self.n >> 1:
            for i, b in enumerate(self.bk):
                if k < len(b):
                    return i, k
                k -= len(b)
        k -= self.n
        for i in range(len(self.bk) - 1, -1, -1):
            k += len(self.bk[i])
            if k >= 0:
                return i, k

    def __getitem__(self, k):
        """小さいほうから k 番目（0 始まり。-1 で最大）"""
        i, j = self._locate(k)
        return self.bk[i][j]

    def pop(self, k=-1):
        """k 番目を取り出す（何も渡さなければ最大）"""
        i, j = self._locate(k)
        return self._remove_at(i, j)

    def lt(self, x):
        """x 未満で最大の値。無ければ None"""
        i = bisect_left(self.mx, x)
        if i < len(self.bk):
            b = self.bk[i]
            j = bisect_left(b, x)
            if j:
                return b[j - 1]
        return self.mx[i - 1] if i else None

    def le(self, x):
        """x 以下で最大の値。無ければ None"""
        i = bisect_right(self.mx, x)
        if i < len(self.bk):
            b = self.bk[i]
            j = bisect_right(b, x)
            if j:
                return b[j - 1]
        return self.mx[i - 1] if i else None

    def gt(self, x):
        """x より大きい最小の値。無ければ None"""
        i = bisect_right(self.mx, x)
        if i == len(self.bk):
            return None
        b = self.bk[i]
        return b[bisect_right(b, x)]

    def ge(self, x):
        """x 以上で最小の値。無ければ None"""
        i = bisect_left(self.mx, x)
        if i == len(self.bk):
            return None
        b = self.bk[i]
        return b[bisect_left(b, x)]
