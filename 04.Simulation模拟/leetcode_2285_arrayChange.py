from collections import defaultdict

class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp = defaultdict(int)
        for i,v in enumerate(nums):
            mp[v] = i
        for a,b in operations:
            pos = mp.pop(a)
            mp[b] = pos
        for k,v in mp.items():
            nums[v] = k
        return nums

if __name__ == "__main__":
    s = Solution()
    nums = [1, 2, 4, 6]
    operations = [[1, 3], [4, 7], [6, 1]]
    print(s.arrayChange(nums, operations))
