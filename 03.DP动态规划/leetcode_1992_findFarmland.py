from collections import defaultdict

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        # 只要一个1的位置左侧或上侧有1，那么就从它们那里继承同一个父亲。同时对于每一个父亲都记录下最后一个孩子，由于遍历顺序是从上往下，从左往右的，因此可以保证最后一个孩子一定是矩阵中最右下角的元素，且父亲一定是矩阵最左上角的元素
        m, n = len(land), len(land[0])
        grid = [[-1]*n for _ in range(m)]
        mp = defaultdict(int)
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0:
                    continue
                grid[i][j] = i*n+j
                if j>0 and land[i][j-1]==1:
                    grid[i][j] = grid[i][j-1]
                if i>0 and land[i-1][j]==1:
                    grid[i][j] = grid[i-1][j]
                mp[grid[i][j]] = i*n+j
        return [[k//n, k%n, v//n, v%n] for k,v in mp.items()]

if __name__ == "__main__":
    s = Solution()
    land = [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
    print(s.findFarmland(land))
