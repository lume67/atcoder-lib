# https://github.com/lume67/atcoder-lib/blob/main/string/kmp.py
def failure(s):
    """fail[i] = s[:i] の「接頭辞 = 接尾辞」となる一番長い長さ（s[:i] 自身は除く）。長さ n+1"""
    n = len(s)
    fail = [0] * (n + 1)
    j = 0
    for i in range(1, n):
        while j > 0 and s[i] != s[j]:
            j = fail[j]
        if s[i] == s[j]:
            j += 1
        fail[i + 1] = j
    return fail

def find_all(s, p):
    """s の中で p が始まる位置のリスト（p は 1 文字以上）"""
    m = len(p)
    fail = failure(p)
    res = []
    j = 0
    for i, c in enumerate(s):
        while j > 0 and c != p[j]:
            j = fail[j]
        if c == p[j]:
            j += 1
        if j == m:
            res.append(i - m + 1)
            j = fail[m]
    return res
