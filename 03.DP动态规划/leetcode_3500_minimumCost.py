from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        # 定义两个前缀和数组sn和sc，其中sn[i]=sum(nums[:i]), sc[i]=sum(cost[:i])
        # 那么根据题目给出的计算公式，可以变形得到一个子数组的代价为：
        #   (sn[r+1]+k*i)*(sc[r+1]-sc[l])=sn[r+1]*(sc[r+1]-sc[l])+k*i*(sc[r+1]-sc[l])
        # 不难发现，加号前面的一项可以直接根据子数组的范围在O(1)的时间内计算出来，但问题出在后面一项的i并不能直接通过子数组的左右端点计算出来。因此可以考虑做一些变换使得它能够更快计算。如果它同样能在O(1)的时间内被表示出来，那么即可用划分动态规划做到O(n^2)的时间计算出答案
        # 因此，单独考虑第二项，注意到它实际上是k*i*sum(cost[l:r+1])，假设整个nums被分成三段A,B,C，那么这三段计算出来的第二项之和实际上是k*(1*costA+2*costB+3*costC)，变换以后可以得到：k*((costA+costB+costC)+(costB+costC)+costC)。其中第一项就相当于从A左端点的位置到cost末尾的元素和；第二项就相当于从B左端点的位置到cost末尾的元素和；第三项就相当于从C左端点的位置到cost末尾的元素和。这样分解之后不难发现，如果对于每一个分出来的子数组[l,r]，都将原式的第二项换成k*(sc[n]-sc[l])，那么在累加之后同样可以得到原先应该得到的值，又因为无论如何分出来的最后一个数组一定是以nums[n-1]结尾的，于是对于一个分出来的子数组[l,r]统计代价时只需累加：
        #   sn[r+1]*(sc[r+1]-sc[l])+k*(sc[n]-sc[l])
        # 即可在最终得到与原来相同的结果。
        
        # 通过上面的变换，即可在O(1)的时间内计算出一个子数组对总代价的贡献。于是可以定义动态规划数组dp，其中dp[i]表示将nums[0:i]分割为子数组的最小代价，那么循环最后一个子数组可能的左端点j，即可得到：
        #   dp[i] = min(dp[i], dp[j]+sn[i]*(sc[i]-sc[j])+k*(sc[n]-sc[j]))
        # 最终返回dp[n]即可
        n = len(nums)
        sn = [0]*(n+1)
        sc = [0]*(n+1)
        for i in range(n):
            sn[i+1] = sn[i]+nums[i]
            sc[i+1] = sc[i]+cost[i]
        
        f = [10**18]*(n+1)
        f[0] = 0
        for i in range(1, n+1):
            for j in range(i):
                f[i] = min(f[i], f[j]+sn[i]*(sc[i]-sc[j])+k*(sc[n]-sc[j]))
        return f[n]

if __name__ == "__main__":
    s = Solution()
    nums = [3, 1, 4]
    cost = [4, 6, 6]
    k = 1
    print(s.minimumCost(nums, cost, k))
