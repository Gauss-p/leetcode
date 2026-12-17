from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        '''
        ### 题目分析
        
        题目要求的是，在给定数组中至多修改一个数后能够得到的最长等差子数组长度。
        
        ### 基本思路
        
        观察到，除了nums本身就是一个等差数组的情况，其他所有情况下都一定是修改
        一个数字后能够获得更长的等差子数组，因此可以直接考虑修改一个数字后的情况。

        修改一个数字，可能使得原先的一个等差子数组增长1，也有可能使得原先两个间隔
        一个数字的两个等差子数组合并，因此可以先将所有等差子数组按照(长度,公差)的
        形式进行压缩，这样在循环的时候即可迅速知道一个等差子数组的全部信息。

        由于存储的时候是按照相邻元素差相同进行记录的，因此如果要判断两个间隔为1的
        等差子数组能否合并，实际上需要分成三段考虑：
            . 等差子数组lst1
            . 数字x
            . 等差子数组lst2
        当且仅当lst1和lst2的公差相同，且lst2[0]-lst1[-1]的值恰好为lst1公差的两倍
        才表示能将lst1和lst2合并。

        或者，如果一个等差数组的后面或前面恰好有两个不成等差的数字，只需要保证外侧的数字
        所在的位置和等差数组符合，即可通过更改夹在中间的数字使得等差数列延长2个数字。
        
        ### 实现方法

        可以用差分数组实现对等差数组公差的合并，但需要注意的是，这样在判断能否合并的时候
        原先的三个部分现在就会变成四个部分，可以在经过合并的列表中四个四个循环，根据合并条件
        判断能否合并。同时，差分数组的长度总比原数组的长度少1，计算时需加上1。

        ### 复杂度
        
        时间复杂度：O(n)
        空间复杂度：O(n)
        '''
        n = len(nums)
        diff = [0]*(n-1) # 计算差分数组
        for i in range(n-1):
            diff[i] = nums[i+1]-nums[i]

        res = 3
        diff.append(float("inf"))
        last = 0
        newDiff = []
        # 将相同的差进行合并，按照(长度,公差)的方式存储
        for i in range(1, n):
            if diff[i] != diff[i-1]:
                res = max(res, i-last+2)
                newDiff.append((i-last, diff[last]))
                last = i
                
        m = len(newDiff)
        # 合并两个间隔为1的等差子数组
        for i in range(m-3):
            d1, d2, d3, d4 = newDiff[i:i+4]
            if d1[1]==d4[1] and d2[0]==d3[0]==1 and d2[1]+d3[1]==d1[1]*2:
                res = max(res, d1[0]+2+d4[0]+1)

        # 判断一个等差子数组是否可以向左或向右延伸2个
        for i in range(m-2):
            d1, d2, d3 = newDiff[i:i+3]
            if d2[0]==d3[0]==1 and d2[1]+d3[1]==d1[1]*2:
                res = max(res, d1[0]+2+1)

            if d1[0]==d2[0]==1 and d1[1]+d2[1]==d3[1]*2:
                res = max(res, d3[0]+2+1)
        
        return min(res, n)

if __name__ == "__main__":
    s = Solution()
    nums = [9, 7, 5, 10, 1]
    print(s.longestArithmetic(nums))
