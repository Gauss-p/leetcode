from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        lst = sorted(Counter(s).values(), reverse = True)
        return sum(lst[k:])

if __name__ == "__main__":
    sl = Solution()
    s = "abc"
    k = 2
    print(sl.minDeletion(s, k))
