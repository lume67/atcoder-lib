# https://github.com/lume67/atcoder-lib/blob/main/string/aho_corasick.py
class AhoCorasick:
    def __init__(self, patterns):
        """patterns: 文字列（か整数のリスト）のリスト。どれも 1 文字以上"""
        ids = {}  # 文字 → 番号（パターンに出てくる文字だけ）
        for p in patterns:
            for c in p:
                if c not in ids:
                    ids[c] = len(ids)
        K = max(1, len(ids))
        child = [{}]  # Trie：child[v][c] = 頂点 v から文字 c で進んだ頂点
        end = [0]     # end[v] = 頂点 v で終わるパターンの数
        node = []     # node[i] = パターン i の最後の頂点
        for p in patterns:
            v = 0
            for ch in p:
                c = ids[ch]
                u = child[v].get(c)
                if u is None:
                    u = len(child)
                    child[v][c] = u
                    child.append({})
                    end.append(0)
                v = u
            end[v] += 1
            node.append(v)
        n = len(child)
        # 失敗リンクを BFS で張る
        # go[v * K + c] = 頂点 v で文字 c を読んだ次の頂点（道が無ければ失敗リンク先から借りる）
        go = [0] * (n * K)
        fail = [0] * n
        order = []    # BFS の順（根は入れない）
        for c, u in child[0].items():
            go[c] = u
            order.append(u)
        for v in order:
            f = fail[v]
            go[v * K:v * K + K] = go[f * K:f * K + K]  # まず失敗リンク先の行き先を写す
            for c, u in child[v].items():
                fail[u] = go[f * K + c]
                go[v * K + c] = u
                order.append(u)
        # out[v] = 頂点 v まで読んだとき、末尾で見つかったパターンの数
        out = end[:]
        for v in order:
            out[v] += out[fail[v]]
        self.ids, self.K, self.go, self.size = ids, K, go, n
        self.fail, self.order, self.node, self.out = fail, order, node, out

    def step(self, v, c):
        """頂点 v で文字 c を読んだ次の頂点"""
        k = self.ids.get(c)
        return 0 if k is None else self.go[v * self.K + k]

    def count(self, text):
        """text の中に各パターンが何回出てくるか（リスト）"""
        ids, K, go = self.ids, self.K, self.go
        visit = [0] * self.size
        v = 0
        for ch in text:
            c = ids.get(ch)
            v = 0 if c is None else go[v * K + c]
            visit[v] += 1
        # 失敗リンクの木で、葉から根へ回数を集める
        fail = self.fail
        for v in reversed(self.order):
            visit[fail[v]] += visit[v]
        return [visit[v] for v in self.node]
