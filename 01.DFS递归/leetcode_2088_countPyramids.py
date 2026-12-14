from typing import List
from functools import cache

class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        # 分析题目，如果能计算出金字塔总数，那么倒金字塔数量只需将grid[::-1]作为原来的grid传入即可得到。如果要统计出grid中的金字塔总数，可以以每一个位置为金字塔顶，统计出可能的金字塔总数，然后累加即可得到总个数。注意到当以一个位置作为塔顶的时候，能够到达的最大层数实际上就等于以它为塔顶可能的金字塔总数加1，可以这样想，为了保证求出的最大金字塔是完整的，且最大层数是n，那么对于该点下一层的三个位置都应该满足它们能够达到的最大层数至少为n-1，因此根据这个即可采用dfs递归的方式求出每一个点能够达到的最大金字塔层数。
        m, n = len(grid), len(grid[0])
        def calc(curGrid):
            @cache
            def dfs(i, j):
                if i<0 or i>=m or j<0 or j>=n or curGrid[i][j] == 0:
                    # 在这里直接减1即可
                    return -1
                return min(dfs(i+1, j-1), dfs(i+1, j), dfs(i+1, j+1))+1
            res = 0
            for i in range(m):
                for j in range(n):
                    res += max(dfs(i, j), 0)
            return res
        return calc(grid)+calc(grid[::-1])

if __name__ == "__main__":
    s = Solution()
    grid = [[0, 1, 1, 0], [1, 1, 1, 1]]
    print(s.countPyramids(grid))
