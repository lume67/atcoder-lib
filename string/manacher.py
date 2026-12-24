# https://github.com/lume67/atcoder-lib/blob/main/string/manacher.py
def manacher(s):
    """長さ 2n-1 のリスト p。s[l:r] が回文 ⇔ p[l + r - 1] >= r - l"""
    a = [ord(c) for c in s] if isinstance(s, str) else list(s)
    n = len(a)
    if n == 0:
        return []
    # 文字のあいだに区切りを入れて、偶数の長さの回文も奇数として扱う
    sep = min(a) - 1
    t = [sep] * (2 * n - 1)
    t[::2] = a
    m = len(t)
    r = [0] * m  # t[i] を中心とする回文の半径（中心を含む）
    i = j = 0
    while i < m:
        while i - j >= 0 and i + j < m and t[i - j] == t[i + j]:
            j += 1
        r[i] = j
        k = 1
        while i - k >= 0 and k + r[i - k] < j:
            r[i + k] = r[i - k]
            k += 1
        i += k
        j -= k
    # 区切りを数えずに、元の s での長さに直す
    return [r[c] if (c + r[c]) % 2 else r[c] - 1 for c in range(m)]
