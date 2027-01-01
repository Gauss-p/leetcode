class Solution:
    def __init__(self, bad):
       self.bad = bad

    def isBadVersion(self, n):
        return n >= bad

    def firstBadVersion(self, n: int) -> int:
        l, r = 1, n
        while l<=r:
            mid = (l+r)//2
            if self.isBadVersion(mid):
                r = mid-1
            else:
                l = mid+1
        return l

if __name__ == "__main__":
    n, bad = 5, 4
    s = Solution(bad)
    print(s.firstBadVersion(n))
