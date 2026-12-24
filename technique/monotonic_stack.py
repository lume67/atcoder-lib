# https://github.com/lume67/atcoder-lib/blob/main/technique/monotonic_stack.py
def prev_smaller(a, eq=False):
    """L[i] = a[j] < a[i] となる最大の j < i（なければ -1）。eq=True なら a[j] <= a[i]"""
    n = len(a)
    L = [-1] * n
    st = []
    for i in range(n):
        x = a[i]
        if eq:
            while st and a[st[-1]] > x:
                st.pop()
        else:
            while st and a[st[-1]] >= x:
                st.pop()
        if st:
            L[i] = st[-1]
        st.append(i)
    return L

def next_smaller(a, eq=False):
    """R[i] = a[j] < a[i] となる最小の j > i（なければ n）。eq=True なら a[j] <= a[i]"""
    n = len(a)
    R = [n] * n
    st = []
    for i in range(n - 1, -1, -1):
        x = a[i]
        if eq:
            while st and a[st[-1]] > x:
                st.pop()
        else:
            while st and a[st[-1]] >= x:
                st.pop()
        if st:
            R[i] = st[-1]
        st.append(i)
    return R

def prev_greater(a, eq=False):
    """L[i] = a[j] > a[i] となる最大の j < i（なければ -1）。eq=True なら a[j] >= a[i]"""
    return prev_smaller([-x for x in a], eq)

def next_greater(a, eq=False):
    """R[i] = a[j] > a[i] となる最小の j > i（なければ n）。eq=True なら a[j] >= a[i]"""
    return next_smaller([-x for x in a], eq)
