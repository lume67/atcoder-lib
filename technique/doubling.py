# https://github.com/lume67/atcoder-lib/blob/main/technique/doubling.py
def build(nxt, LOG):
    """db[k][v] = v から 2^k 回進んだ先"""
    n = len(nxt)
    db = [nxt[:]]
    for k in range(LOG - 1):
        prev = db[k]
        db.append([prev[prev[v]] for v in range(n)])
    return db

def jump(db, v, K):
    """v から K 回進んだ先"""
    k = 0
    while K:
        if K & 1:
            v = db[k][v]
        K >>= 1
        k += 1
    return v
