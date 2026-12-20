from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        for i in range(n):
            mn = 10**18
            mx = -10**18
            for j in range(i, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])
                res += mx-mn
        return res

if __name__ == "__main__":
    s = Solution()
    nums = [1,2,3]
    print(s.subArrayRanges(nums))
