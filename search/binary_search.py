# https://github.com/lume67/atcoder-lib/blob/main/search/binary_search.py
def meguru(ok, ng, is_ok):
    """is_ok(ok) が True、is_ok(ng) が False。ok < ng なら条件を満たす最大、ok > ng なら最小の整数を返す"""
    while abs(ok - ng) > 1:
        mid = (ok + ng) // 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    return ok

def meguru_float(ok, ng, is_ok, times=100):
    """実数版。times 回まわす（100 回で幅は 2^-100 倍）"""
    for _ in range(times):
        mid = (ok + ng) / 2
        if is_ok(mid):
            ok = mid
        else:
            ng = mid
    return ok
