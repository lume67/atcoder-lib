# https://github.com/lume67/atcoder-lib/blob/main/string/trie.py
class Trie:
    def __init__(self):
        self.child = [{}]  # child[v][c] = 頂点 v から文字 c で進んだ頂点
        self.cnt = [0]     # cnt[v] = 頂点 v を通る文字列の数
        self.end = [0]     # end[v] = 頂点 v で終わる文字列の数

    def add(self, s):
        """s を加えて、s の最後の頂点を返す"""
        child, cnt = self.child, self.cnt
        v = 0
        cnt[0] += 1
        for c in s:
            nx = child[v].get(c)
            if nx is None:
                nx = len(child)
                child[v][c] = nx
                child.append({})
                cnt.append(0)
                self.end.append(0)
            v = nx
            cnt[v] += 1
        self.end[v] += 1
        return v

    def find(self, s):
        """s の最後の頂点。無ければ -1"""
        v = 0
        for c in s:
            v = self.child[v].get(c, -1)
            if v == -1:
                return -1
        return v

    def count_prefix(self, s):
        """s で始まる文字列の数"""
        v = self.find(s)
        return 0 if v == -1 else self.cnt[v]
