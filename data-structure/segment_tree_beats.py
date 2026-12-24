# https://github.com/lume67/atcoder-lib/blob/main/data-structure/segment_tree_beats.py
_INF = 1 << 62   # 「無い」の印


class SegTreeBeats:
    """区間 chmin・区間 chmax・区間加算と、区間の和・最大・最小（Segment Tree Beats）"""

    def __init__(self, a):
        n = len(a)
        lg = max(n - 1, 0).bit_length()
        size = 1 << lg
        self.n, self.lg, self.size = n, lg, size
        m = 2 * size
        self.mx = [-_INF] * m   # 最大
        self.mx2 = [-_INF] * m  # 2 番目に大きい値（無ければ -_INF）
        self.cmx = [0] * m     # 最大の個数
        self.mn = [_INF] * m    # 最小
        self.mn2 = [_INF] * m   # 2 番目に小さい値（無ければ _INF）
        self.cmn = [0] * m     # 最小の個数
        self.sm = [0] * m      # 和
        self.lz = [0] * m      # まだ子に伝えていない加算
        self.ln = [0] * m      # 範囲に入っている要素の数
        for i, v in enumerate(a):
            k = size + i
            self.mx[k] = self.mn[k] = self.sm[k] = v
            self.cmx[k] = self.cmn[k] = self.ln[k] = 1
        for k in range(size - 1, 0, -1):
            self.ln[k] = self.ln[2 * k] + self.ln[2 * k + 1]
            self._pull(k)

    # ---- ノード 1 個への操作 ----

    def _pull(self, k):
        """子 2 つから k の値を計算し直す"""
        a = 2 * k
        b = a + 1
        sm = self.sm
        sm[k] = sm[a] + sm[b]
        # 最大・2 番目の最大・最大の個数
        mx, mx2, cmx = self.mx, self.mx2, self.cmx
        p, q = mx[a], mx[b]
        if p > q:
            mx[k] = p
            cmx[k] = cmx[a]
            s = mx2[a]
            mx2[k] = s if s > q else q
        elif p < q:
            mx[k] = q
            cmx[k] = cmx[b]
            s = mx2[b]
            mx2[k] = s if s > p else p
        else:
            mx[k] = p
            cmx[k] = cmx[a] + cmx[b]
            s, t = mx2[a], mx2[b]
            mx2[k] = s if s > t else t
        # 最小・2 番目の最小・最小の個数
        mn, mn2, cmn = self.mn, self.mn2, self.cmn
        p, q = mn[a], mn[b]
        if p < q:
            mn[k] = p
            cmn[k] = cmn[a]
            s = mn2[a]
            mn2[k] = s if s < q else q
        elif p > q:
            mn[k] = q
            cmn[k] = cmn[b]
            s = mn2[b]
            mn2[k] = s if s < p else p
        else:
            mn[k] = p
            cmn[k] = cmn[a] + cmn[b]
            s, t = mn2[a], mn2[b]
            mn2[k] = s if s < t else t

    def _ap_add(self, k, x):
        """k の範囲の全部に x を足す"""
        self.mx[k] += x
        self.mn[k] += x
        if self.mx2[k] != -_INF:
            self.mx2[k] += x
        if self.mn2[k] != _INF:
            self.mn2[k] += x
        self.sm[k] += x * self.ln[k]
        self.lz[k] += x

    def _ap_chmin(self, k, x):
        """mx2[k] < x < mx[k] のとき：最大だけを x に下げる"""
        mx = self.mx
        self.sm[k] += (x - mx[k]) * self.cmx[k]
        if mx[k] == self.mn[k]:          # 値が 1 種類
            self.mn[k] = x
        elif mx[k] == self.mn2[k]:       # 値が 2 種類
            self.mn2[k] = x
        mx[k] = x

    def _ap_chmax(self, k, x):
        """mn[k] < x < mn2[k] のとき：最小だけを x に上げる"""
        mn = self.mn
        self.sm[k] += (x - mn[k]) * self.cmn[k]
        if mn[k] == self.mx[k]:
            self.mx[k] = x
        elif mn[k] == self.mx2[k]:
            self.mx2[k] = x
        mn[k] = x

    def _push(self, k):
        """k にたまっている操作を子 2 つに伝える"""
        a, b = 2 * k, 2 * k + 1
        z = self.lz[k]
        if z:
            self._ap_add(a, z)
            self._ap_add(b, z)
            self.lz[k] = 0
        mx, mn = self.mx, self.mn
        if mx[a] > mx[k]:
            self._ap_chmin(a, mx[k])
        if mx[b] > mx[k]:
            self._ap_chmin(b, mx[k])
        if mn[a] < mn[k]:
            self._ap_chmax(a, mn[k])
        if mn[b] < mn[k]:
            self._ap_chmax(b, mn[k])

    # ---- 範囲がまるごと入るノード k の下での chmin / chmax ----

    def _chmin_sub(self, k, x):
        mx, mx2 = self.mx, self.mx2
        if mx[k] <= x:                   # 何も変わらない
            return
        if mx2[k] < x:                   # 最大だけ書き換えれば済む
            self._ap_chmin(k, x)
            return
        st = [k]
        order = []
        while st:
            v = st.pop()
            if mx[v] <= x:               # 何も変わらない
                continue
            if mx2[v] < x:               # 最大だけ書き換えれば済む
                self._ap_chmin(v, x)
                continue
            self._push(v)                # 済まないので子へ下りる
            order.append(v)
            st.append(2 * v)
            st.append(2 * v + 1)
        for v in reversed(order):        # 下から計算し直す
            self._pull(v)

    def _chmax_sub(self, k, x):
        mn, mn2 = self.mn, self.mn2
        if mn[k] >= x:
            return
        if mn2[k] > x:
            self._ap_chmax(k, x)
            return
        st = [k]
        order = []
        while st:
            v = st.pop()
            if mn[v] >= x:
                continue
            if mn2[v] > x:
                self._ap_chmax(v, x)
                continue
            self._push(v)
            order.append(v)
            st.append(2 * v)
            st.append(2 * v + 1)
        for v in reversed(order):
            self._pull(v)

    # ---- 区間 [l, r) への操作と質問 ----

    def _nodes(self, l, r):
        """(両端の上にあるノード, [l, r) をちょうど覆うノード) の一覧を返す"""
        # ends は上から順。ends にたまっている操作は、ここで子に伝えておく
        l += self.size
        r += self.size
        ends = []
        for i in range(self.lg, 0, -1):
            if (l >> i) << i != l:
                ends.append(l >> i)
            if (r >> i) << i != r:
                ends.append((r - 1) >> i)
        for k in ends:
            self._push(k)
        nodes = []
        while l < r:
            if l & 1:
                nodes.append(l)
                l += 1
            if r & 1:
                r -= 1
                nodes.append(r)
            l >>= 1
            r >>= 1
        return ends, nodes

    def chmin(self, l, r, x):
        """a[l] から a[r-1] を、それぞれ min(a[i], x) にする"""
        ends, nodes = self._nodes(l, r)
        for k in nodes:
            self._chmin_sub(k, x)
        for k in reversed(ends):         # 下から計算し直す
            self._pull(k)

    def chmax(self, l, r, x):
        """a[l] から a[r-1] を、それぞれ max(a[i], x) にする"""
        ends, nodes = self._nodes(l, r)
        for k in nodes:
            self._chmax_sub(k, x)
        for k in reversed(ends):
            self._pull(k)

    def add(self, l, r, x):
        """a[l] から a[r-1] に x を足す"""
        ends, nodes = self._nodes(l, r)
        for k in nodes:
            self._ap_add(k, x)
        for k in reversed(ends):
            self._pull(k)

    def sum(self, l, r):
        """a[l] から a[r-1] までの和"""
        sm = self.sm
        res = 0
        for k in self._nodes(l, r)[1]:
            res += sm[k]
        return res

    def max(self, l, r):
        """a[l] から a[r-1] までの最大（l < r にすること）"""
        mx = self.mx
        res = -_INF
        for k in self._nodes(l, r)[1]:
            if mx[k] > res:
                res = mx[k]
        return res

    def min(self, l, r):
        """a[l] から a[r-1] までの最小（l < r にすること）"""
        mn = self.mn
        res = _INF
        for k in self._nodes(l, r)[1]:
            if mn[k] < res:
                res = mn[k]
        return res
