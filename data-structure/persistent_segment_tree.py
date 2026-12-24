# https://github.com/lume67/atcoder-lib/blob/main/data-structure/persistent_segment_tree.py
class PersistentSegTree:
    """昔の版も残るセグメント木（1 点に足す・区間の和）。版は根の番号で表す"""

    def __init__(self, n):
        self.n = n
        # ノード v の左の子 L[v]・右の子 R[v]・範囲の和 V[v]
        # 0 番は「全部 0 の木」。子も 0 番なので、何段下りても 0 番のまま
        self.L = [0]
        self.R = [0]
        self.V = [0]

    def add(self, root, i, x):
        """root の版で a[i] に x を足した、新しい版の根を返す（root の版はそのまま残る）"""
        L, R, V = self.L, self.R, self.V
        new_root = len(V)
        v = root
        lo, hi = 0, self.n
        while True:
            # 通ったノード v の写しを作る（和は x 増える）
            cur = len(V)
            V.append(V[v] + x)
            L.append(L[v])
            R.append(R[v])
            if hi - lo == 1:
                return new_root
            mid = (lo + hi) // 2
            # 次に作るノード（番号 cur + 1）を、進む側の子にする
            if i < mid:
                L[cur] = cur + 1
                v = L[v]
                hi = mid
            else:
                R[cur] = cur + 1
                v = R[v]
                lo = mid

    def sum(self, root, l, r):
        """root の版で a[l] から a[r-1] までの和"""
        L, R, V = self.L, self.R, self.V
        res = 0
        st = [(root, 0, self.n)]
        while st:
            v, lo, hi = st.pop()
            if v == 0 or hi <= l or r <= lo:
                continue
            if l <= lo and hi <= r:
                res += V[v]
                continue
            mid = (lo + hi) // 2
            st.append((L[v], lo, mid))
            st.append((R[v], mid, hi))
        return res

    def kth(self, ra, rb, k):
        """(rb の版) − (ra の版) を個数の表と見て、小さいほうから k 番目（0 始まり）の添字"""
        L, R, V = self.L, self.R, self.V
        lo, hi = 0, self.n
        while hi - lo > 1:
            mid = (lo + hi) // 2
            c = V[L[rb]] - V[L[ra]]   # 左半分にある個数
            if k < c:
                ra, rb = L[ra], L[rb]
                hi = mid
            else:
                k -= c
                ra, rb = R[ra], R[rb]
                lo = mid
        return lo
