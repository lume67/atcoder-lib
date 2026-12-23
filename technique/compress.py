# https://github.com/lume67/atcoder-lib/blob/main/technique/compress.py
def compress(A):
    """座標圧縮。(B, xs) を返す。B[i] = A[i] が何番目に小さいか（0 始まり）、xs = 値を小さい順に（重複なし）"""
    xs = sorted(set(A))
    index = {x: i for i, x in enumerate(xs)}
    return [index[a] for a in A], xs
