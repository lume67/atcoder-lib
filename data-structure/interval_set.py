# https://github.com/lume67/atcoder-lib/blob/main/data-structure/interval_set.py
class IntervalSet:
    """整数の区間 [l, r) をくっつけながら持つ。data-structure/sorted_multiset.py の SortedMultiset を使う"""

    def __init__(self):
        self.L = SortedMultiset()  # 区間の左端（重ならないので同じ値は入らない）
        self.R = {}                # 左端 → 右端（右端は含まない）
        self.total = 0             # 区間に含まれる整数の個数の合計

    def __len__(self):
        return len(self.L)

    def __iter__(self):
        for l in self.L:
            yield l, self.R[l]

    def _put(self, l, r):
        self.L.add(l)
        self.R[l] = r
        self.total += r - l

    def _erase(self, l):
        self.L.discard(l)
        self.total -= self.R.pop(l) - l

    def find(self, x):
        """x を含む区間 (l, r)。無ければ None"""
        l = self.L.le(x)
        if l is not None and x < self.R[l]:
            return l, self.R[l]
        return None

    def add(self, l, r):
        """[l, r) を足す。重なる・となり合う区間とはくっつける。新しく増えた個数を返す"""
        if l >= r:
            return 0
        before = self.total
        p = self.L.le(l)
        if p is not None and self.R[p] >= l:   # 左の区間とつながる
            l = p
            r = max(r, self.R[p])
            self._erase(p)
        while True:                            # 右にある区間を飲み込む
            q = self.L.ge(l)
            if q is None or q > r:
                break
            r = max(r, self.R[q])
            self._erase(q)
        self._put(l, r)
        return self.total - before

    def remove(self, l, r):
        """[l, r) を取り除く。区間は切る。取り除いた個数を返す"""
        if l >= r:
            return 0
        before = self.total
        p = self.L.lt(l)
        if p is not None and self.R[p] > l:    # l をまたぐ区間を切る
            pr = self.R[p]
            self._erase(p)
            self._put(p, l)
            if pr > r:
                self._put(r, pr)
        while True:
            q = self.L.ge(l)
            if q is None or q >= r:
                break
            qr = self.R[q]
            self._erase(q)
            if qr > r:
                self._put(r, qr)
        return before - self.total

    def mex(self, x=0):
        """x 以上で、どの区間にも入っていない最小の整数"""
        t = self.find(x)
        return t[1] if t else x
