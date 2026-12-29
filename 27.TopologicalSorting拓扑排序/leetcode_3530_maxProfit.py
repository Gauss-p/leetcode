from typing import List
from functools import cache

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # 通过edges可以得到访问一个节点i之前需要访问的所有节点集合，定义dfs(S)表示在已经访问了集合S内所有节点之后，将剩下节点访问完能够得到的最大利润。注意到题目要求按照拓扑排序来访问节点，也就意味着在访问一个节点之前必须访问所有指向它的节点。这时，用二进制数来表示节点集合即可快速判断是否已经访问完一个节点的所有前置节点。同时，访问一个节点的时候，也可以根据S中置位数量来得到这个节点的访问顺序是第几个，即可得到它对答案的贡献。
        if len(edges) == 0:
            return sum((i+1)*v for i,v in enumerate(sorted(score)))
        
        pre = [0]*n
        for u,v in edges:
            pre[v] |= (1<<u)
        
        @cache
        def dfs(s):
            res = 0
            for i in range(n):
                if (s>>i)&1:
                    continue
                if s&pre[i] == pre[i]:
                    res = max(res, dfs(s|(1<<i))+score[i]*(s.bit_count()+1))
            return res
        return dfs(0)

if __name__ == "__main__":
    s = Solution()
    n = 2
    edges = [[0, 1]]
    score = [2, 3]
    print(s.maxProfit(n, edges, score))
