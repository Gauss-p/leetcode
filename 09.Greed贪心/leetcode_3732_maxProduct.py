from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        return max(abs(nums[0]*nums[-1]), abs(nums[0]*nums[1]), abs(nums[-1]*nums[-2]))*100000

if __name__ == "__main__":
    s = Solution()
    nums = [-5, 7, 0]
    print(s.maxProduct(nums))
