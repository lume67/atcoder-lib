# https://github.com/lume67/atcoder-lib/blob/main/technique/run_length.py
def run_length(S):
    """ランレングス圧縮。[(値, 続く個数), ...] を返す。例："aaabbc" → [('a', 3), ('b', 2), ('c', 1)]"""
    runs = []
    for c in S:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    return [(c, n) for c, n in runs]
