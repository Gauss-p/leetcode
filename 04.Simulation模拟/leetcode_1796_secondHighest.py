class Solution:
    def secondHighest(self, s: str) -> int:
        a, b = -1, -1
        for i in s:
            if not i.isdigit():
                continue
            cur = int(i)
            if cur > b:
                a, b = b, cur
            elif cur < b and cur > a:
                a = cur
        return a

if __name__ == "__main__":
    sl = Solution()
    s = "dfa12321afd"
    print(sl.secondHighest(s))
