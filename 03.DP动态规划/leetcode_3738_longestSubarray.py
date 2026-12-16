from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # 定义动态规划数组f，其中：
        #   1.f[i][0]表示以i为结尾且不用任何替换能够得到的最长非递减子数组；
        #   2.f[i][1]表示以i为结尾且替换一个元素后能够得到的最长非递减子数组。
        # 首先不考虑任何替换，如果nums[i-1]本身就小于等于nums[i]，那么说明不需要用任何的替换就可以使得以i-1为结尾的非递减子数组直接延伸一个位置，也就意味着f[i][0]=f[i-1][0]+1，f[i][1]=f[i-1][1]+1。而如果nums[i-1]>nums[i]，那么以i结尾且不做替换的非递减子数组最大也只能长度为1，因此这种情况下一定有f[i][0] = 1
        # 然后考虑替换nums中的元素。注意到如果nums[i-2]<=nums[i]，那么一定可以通过一次替换nums[i-1]使得nums[i-2], nums[i-1], nums[i]满足非递减的关系，也就意味着在进行一次替换的前提下，以i结尾的非递减子数组可以从i-2结尾的非递减数组转移过来，即f[i][1] = f[i-2][0]+2。
        # 需要注意的是，无论如何，只要i>=1都有f[i][1]=2，因此需要注意取最大值。
        n = len(nums)
        f = [[0,0] for _ in range(n)]
        f[0] = [1,1]
        res = 1
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                f[i][0] = f[i-1][0]+1
                f[i][1] = f[i-1][1]+1
            else:
                f[i][0] = 1
            if i>=2 and nums[i] >= nums[i-2]:
                f[i][1] = max(f[i][1], f[i-2][0]+2)
            else:
                f[i][1] = max(f[i][1], 2)
            res = max(res, f[i-1][0]+1, f[i][1])
        return res

if __name__ == "__main__":
    s = Solution()
    nums = [1,2,3,1,2]
    print(s.longestSubarray(nums))
