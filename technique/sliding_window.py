# https://github.com/lume67/atcoder-lib/blob/main/technique/sliding_window.py
from collections import deque

def sliding_min(a, k):
    """res[i] = min(a[i:i+k])。長さは len(a) - k + 1"""
    res = []
    dq = deque()  # 添字。a の値が小さい順に並ぶ
    for i, x in enumerate(a):
        while dq and a[dq[-1]] >= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(a[dq[0]])
    return res

def sliding_max(a, k):
    """res[i] = max(a[i:i+k])。長さは len(a) - k + 1"""
    res = []
    dq = deque()  # 添字。a の値が大きい順に並ぶ
    for i, x in enumerate(a):
        while dq and a[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            res.append(a[dq[0]])
    return res
