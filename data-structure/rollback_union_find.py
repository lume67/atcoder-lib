# https://github.com/lume67/atcoder-lib/blob/main/data-structure/rollback_union_find.py
class RollbackUnionFind:
    """undo できる Union-Find。経路圧縮をせず、大きさでつなぐだけ（find は O(log N)）"""

    def __init__(self, n):
        self.par = [-1] * n   # 負の値は「根で、サイズが -値」
        self.history = []     # union ごとに (x, par[x], y, par[y]) を積む
        self.count = n        # グループの数

    def find(self, x):
        while self.par[x] >= 0:
            x = self.par[x]
        return x

    def union(self, x, y):
        """併合する。すでに同じグループなら False（そのときも履歴は 1 つ積む）"""
        x = self.find(x)
        y = self.find(y)
        self.history.append((x, self.par[x], y, self.par[y]))
        if x == y:
            return False
        if self.par[x] > self.par[y]:   # 大きいほうを x に
            x, y = y, x
        self.par[x] += self.par[y]
        self.par[y] = x
        self.count -= 1
        return True

    def undo(self):
        """最後の union を取り消す"""
        x, px, y, py = self.history.pop()
        self.par[x] = px
        self.par[y] = py
        if x != y:
            self.count += 1

    def snapshot(self):
        """今の状態の番号（rollback に渡す）"""
        return len(self.history)

    def rollback(self, t):
        """snapshot() が t を返したときの状態まで戻す"""
        while len(self.history) > t:
            self.undo()

    def same(self, x, y):
        return self.find(x) == self.find(y)

    def size(self, x):
        return -self.par[self.find(x)]
