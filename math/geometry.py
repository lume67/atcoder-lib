# https://github.com/lume67/atcoder-lib/blob/main/math/geometry.py
def cross(o, a, b):
    """外積 (a - o) × (b - o)。o→a→b が左回りなら正、右回りなら負、一直線なら 0"""
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def dot(o, a, b):
    """内積 (a - o)・(b - o)。角 aob が鋭角なら正、直角なら 0、鈍角なら負"""
    return (a[0] - o[0]) * (b[0] - o[0]) + (a[1] - o[1]) * (b[1] - o[1])

def ccw(o, a, b):
    """o→a→b の向き。左回り 1、右回り -1、一直線 0"""
    c = cross(o, a, b)
    return (c > 0) - (c < 0)

def intersect(a, b, c, d):
    """線分 ab と線分 cd が交わるか（端が触れる・重なるのも含む）"""
    d1 = ccw(a, b, c)
    d2 = ccw(a, b, d)
    d3 = ccw(c, d, a)
    d4 = ccw(c, d, b)
    if d1 == d2 == d3 == d4 == 0:
        # 4 点が一直線：x と y の範囲が重なるか
        return (min(a[0], b[0]) <= max(c[0], d[0]) and min(c[0], d[0]) <= max(a[0], b[0])
                and min(a[1], b[1]) <= max(c[1], d[1]) and min(c[1], d[1]) <= max(a[1], b[1]))
    return d1 * d2 <= 0 and d3 * d4 <= 0

def area2(P):
    """多角形 P（頂点を順に並べたリスト）の面積の 2 倍。左回りなら正、右回りなら負"""
    s = 0
    n = len(P)
    for i in range(n):
        x1, y1 = P[i]
        x2, y2 = P[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return s
