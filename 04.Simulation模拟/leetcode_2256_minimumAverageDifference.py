from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        tot = sum(nums)
        n = len(nums)
        mn = 10**18
        indx = 0
        rear = 0
        for i in range(n-1, -1, -1):
            cur = abs(rear//(n-i-1)-(tot-rear)//(i+1)) if i<n-1 else tot//n
            if cur <= mn:
                mn = cur
                indx = i
            rear += nums[i]
        return indx

if __name__ == "__main__":
    s = Solution()
    nums = [2, 5, 3, 9, 5, 3]
    print(s.minimumAverageDifference(nums))
