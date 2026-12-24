# https://github.com/lume67/atcoder-lib/blob/main/string/suffix_automaton.py
class SuffixAutomaton:
    def __init__(self, s):
        """s は文字列か整数のリスト。状態 0 が空の文字列"""
        ids = {}  # 文字 → 番号（s に出てくる文字だけ）
        for c in s:
            if c not in ids:
                ids[c] = len(ids)
        K = max(1, len(ids))
        nxt = [-1] * K  # nxt[v * K + c] = 状態 v から文字 c で進んだ先（無ければ -1）
        link = [-1]     # link[v] = 接尾辞リンク
        ln = [0]        # ln[v] = 状態 v の一番長い文字列の長さ
        orig = [0]      # orig[v] = 1 なら clone でない（文字を足したときに作った状態）
        last = 0
        for ch in s:
            c = ids[ch]
            cur = len(ln)
            nxt.extend([-1] * K)
            link.append(0)
            ln.append(ln[last] + 1)
            orig.append(1)
            p = last
            while p != -1 and nxt[p * K + c] == -1:
                nxt[p * K + c] = cur
                p = link[p]
            if p != -1:
                q = nxt[p * K + c]
                if ln[p] + 1 == ln[q]:
                    link[cur] = q
                else:
                    # q を分ける：長さ ln[p]+1 までの部分を clone にする
                    cl = len(ln)
                    nxt.extend(nxt[q * K:q * K + K])
                    link.append(link[q])
                    ln.append(ln[p] + 1)
                    orig.append(0)
                    while p != -1 and nxt[p * K + c] == q:
                        nxt[p * K + c] = cl
                        p = link[p]
                    link[q] = cl
                    link[cur] = cl
            last = cur
        self.ids, self.K, self.next = ids, K, nxt
        self.link, self.len, self.last = link, ln, last
        self.size = len(ln)
        self._orig = orig
        self._cnt = None

    def step(self, v, c):
        """状態 v から文字 c で進んだ先。無ければ -1"""
        k = self.ids.get(c)
        return -1 if k is None else self.next[v * self.K + k]

    def order(self):
        """状態を len の小さい順に並べたリスト"""
        ln = self.len
        bucket = [0] * (ln[self.last] + 2)
        for x in ln:
            bucket[x + 1] += 1
        for i in range(1, len(bucket)):
            bucket[i] += bucket[i - 1]
        res = [0] * self.size
        for v in range(self.size):
            res[bucket[ln[v]]] = v
            bucket[ln[v]] += 1
        return res

    def occurrences(self):
        """cnt[v] = 状態 v の文字列が s に出てくる回数"""
        if self._cnt is None:
            cnt = self._orig[:]
            link = self.link
            for v in reversed(self.order()):
                if v:
                    cnt[link[v]] += cnt[v]
            self._cnt = cnt
        return self._cnt

    def find(self, t):
        """t を読んだ先の状態。t が s の部分文字列でなければ -1"""
        v = 0
        for c in t:
            v = self.step(v, c)
            if v == -1:
                return -1
        return v

    def count(self, t):
        """t が s に出てくる回数（t は 1 文字以上）"""
        v = self.find(t)
        return 0 if v == -1 else self.occurrences()[v]

    def distinct(self):
        """s の異なる部分文字列の数（空の文字列は数えない）"""
        ln, link = self.len, self.link
        return sum(ln[v] - ln[link[v]] for v in range(1, self.size))

    def lcs(self, t):
        """s と t の最長共通部分文字列 (長さ L, 開始位置 i)。t[i:i+L] が答え"""
        ids, K, nxt, link, ln = self.ids, self.K, self.next, self.link, self.len
        v = 0
        l = 0
        best, pos = 0, 0
        for i, ch in enumerate(t):
            c = ids.get(ch)
            if c is None:  # s に無い文字：最初から
                v = l = 0
                continue
            while v and nxt[v * K + c] == -1:
                v = link[v]
                l = ln[v]
            if nxt[v * K + c] != -1:
                v = nxt[v * K + c]
                l += 1
            if l > best:
                best, pos = l, i - l + 1
        return best, pos
