# https://github.com/lume67/atcoder-lib/blob/main/math/xor_basis.py
class XorBasis:
    def __init__(self, LOG=60):
        """値が 2^LOG 未満の数を入れる XOR 基底"""
        self.LOG = LOG
        self.base = [0] * LOG
        self.rank = 0

    def add(self, x):
        """x を入れる。作れる値が増えたら True、もう作れたなら False"""
        for k in range(self.LOG - 1, -1, -1):
            if x >> k & 1:
                if self.base[k] == 0:
                    self.base[k] = x
                    self.rank += 1
                    return True
                x ^= self.base[k]
        return False

    def can_make(self, x):
        """入れた数からいくつか選んで XOR すると x になるか（何も選ばなければ 0）"""
        for k in range(self.LOG - 1, -1, -1):
            if x >> k & 1:
                if self.base[k] == 0:
                    return False
                x ^= self.base[k]
        return True

    def max_xor(self, x=0):
        """x に、入れた数からいくつか選んで XOR したときの最大値"""
        for k in range(self.LOG - 1, -1, -1):
            if x ^ self.base[k] > x:
                x ^= self.base[k]
        return x
