# https://github.com/lume67/atcoder-lib/blob/main/search/ternary_search.py
def ternary_min(lo, hi, f):
    """下に凸な f について、lo 以上 hi 以下で f が最小になる整数 x を返す"""
    ng, ok = lo - 1, hi  # f(x) <= f(x + 1) となる最小の x を二分探索で探す
    while ok - ng > 1:
        mid = (ng + ok) // 2
        if f(mid) <= f(mid + 1):
            ok = mid
        else:
            ng = mid
    return ok

def ternary_min_float(lo, hi, f, times=200):
    """下に凸な f について、lo 以上 hi 以下で f が最小になる実数 x を返す"""
    for _ in range(times):
        m1 = (lo * 2 + hi) / 3
        m2 = (lo + hi * 2) / 3
        if f(m1) < f(m2):
            hi = m2
        else:
            lo = m1
    return (lo + hi) / 2
