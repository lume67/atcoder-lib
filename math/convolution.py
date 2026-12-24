# https://github.com/lume67/atcoder-lib/blob/main/math/convolution.py
import numpy as np

def convolve(a, b):
    """c[k] = Σ a[i] * b[k - i]（mod なし）。c の値が 10^12 くらいまでなら正確"""
    if len(a) == 0 or len(b) == 0:
        return []
    n = len(a) + len(b) - 1
    size = 1 << (n - 1).bit_length()
    fa = np.fft.rfft(np.array(a, dtype=np.float64), size)
    fb = np.fft.rfft(np.array(b, dtype=np.float64), size)
    c = np.rint(np.fft.irfft(fa * fb, size)[:n])
    return c.astype(np.int64).tolist()

def convolve_mod(a, b, mod=998244353):
    """c[k] = Σ a[i] * b[k - i] を mod で割った余り（mod < 2^30）"""
    if len(a) == 0 or len(b) == 0:
        return []
    n = len(a) + len(b) - 1
    size = 1 << (n - 1).bit_length()
    a = np.array(a, dtype=np.int64) % mod
    b = np.array(b, dtype=np.int64) % mod
    # 10 bit ずつ 3 つに分けて、誤差が出ない大きさにしてから掛ける
    fa = [np.fft.rfft((a >> (10 * i)) & 1023, size) for i in range(3)]
    fb = [np.fft.rfft((b >> (10 * i)) & 1023, size) for i in range(3)]
    c = np.zeros(n, dtype=np.int64)
    for d in range(4, -1, -1):
        f = sum(fa[i] * fb[d - i] for i in range(3) if 0 <= d - i <= 2)
        x = np.rint(np.fft.irfft(f, size)[:n]).astype(np.int64) % mod
        c = (c * 1024 + x) % mod
    return c.tolist()
