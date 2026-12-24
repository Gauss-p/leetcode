from math import sqrt

class Solution:
    def bulbSwitch(self, n: int) -> int:
        # 注意到，若将位置从1开始编号，那么一个位置i总共会被操作i的因数个数次，同时只有完全平方数的因数个数是奇数，因此答案就是n以内的完全平方数个数，即int(sqrt(n))
        return int(sqrt(n))

if __name__ == "__main__":
    s = Solution()
    n = 3
    print(s.bulbSwitch(n))
