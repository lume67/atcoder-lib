# https://github.com/lume67/atcoder-lib/blob/main/dp/lis.py
from bisect import bisect_left, bisect_right

def lis(a, strict=True):
    """最長増加部分列の長さ（strict=False なら同じ値が続いてもよい）"""
    find = bisect_left if strict else bisect_right
    tail = []
    for x in a:
        i = find(tail, x)
        if i == len(tail):
            tail.append(x)
        else:
            tail[i] = x
    return len(tail)

def lis_restore(a, strict=True):
    """最長増加部分列を 1 つ、添字のリストで返す"""
    find = bisect_left if strict else bisect_right
    tail = []
    pos = []
    for x in a:
        i = find(tail, x)
        if i == len(tail):
            tail.append(x)
        else:
            tail[i] = x
        pos.append(i)
    k = len(tail) - 1
    res = []
    for i in range(len(a) - 1, -1, -1):
        if pos[i] == k:
            res.append(i)
            k -= 1
    return res[::-1]
