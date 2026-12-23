# https://github.com/lume67/atcoder-lib/blob/main/technique/prefix_sum.py
def prefix_sum(a):
    """s[i] = a[0] + ... + a[i-1]（長さ len(a)+1）。区間 [l, r) の和は s[r] - s[l]"""
    s = [0] * (len(a) + 1)
    for i, x in enumerate(a):
        s[i + 1] = s[i] + x
    return s

def prefix_sum_2d(A):
    """s[y][x] = 左上 (0, 0) から (y-1, x-1) までの長方形の和（大きさ (H+1) x (W+1)）"""
    H = len(A)
    W = len(A[0]) if H else 0
    s = [[0] * (W + 1) for _ in range(H + 1)]
    for y in range(H):
        for x in range(W):
            s[y + 1][x + 1] = s[y][x + 1] + s[y + 1][x] - s[y][x] + A[y][x]
    return s

def rect_sum(s, y1, x1, y2, x2):
    """行 y1 以上 y2 未満、列 x1 以上 x2 未満の長方形の和"""
    return s[y2][x2] - s[y1][x2] - s[y2][x1] + s[y1][x1]
