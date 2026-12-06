# 2097. 合法重新排列数对
# https://leetcode.cn/problems/valid-arrangement-of-pairs/description/?envType=daily-question&envId=2026-12-06

from typing import List
from collections import defaultdict

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        # 这实际上就是一个有向图的一笔画问题，可以用欧拉图来解决该问题。根据欧拉图的定义，共有两种可以一笔画完的图：1.完全欧拉图，即图中每一个点的入度和出度都相等，此时，无论从哪个点开始都可以一笔画完所有边；2.半欧拉图，即图中只有一个点的出度比入度多1，此时只有从这一个点开始才能一笔画完所有边。又因为题目已经保证给出的pairs至少存在一个合法的重新排列，那么它必然属于完全欧拉图和半欧拉图之一，只需要对每个点统计出其出度和入度。若存在一个点恰好满足出度比入度多1，那么说明这个图是半欧拉图，且该点就应该是重排pairs的起点。否则，不存在任何点出度比入度多1，则这个图是完全欧拉图，只需任选一个点作为起点即可保证可以一笔画完所有边。
        # 需要注意的是，当确定了起点后，还需要用dfs来求出边的顺序。这里需要用Hierholzer算法来求解欧拉图问题，即对于每个点x都循环它指向的元素y，然后先进入子递归，递归出来后才将边[x,y]加入答案中。这样的计算顺序会导致最终得出的答案是倒序的，但它的正确性在于，先递归后加边可以保证图的终点位置最先被加入答案中，这样在将答案倒过来后一定可以保证终点位置处在返回答案的末端。如果先加边后递归，则可能出现终点位置被加到数组中间的情况，这就无法符合题目要求了。
        g = defaultdict(list)
        inDeg = defaultdict(int)
        for a,b in pairs:
            g[a].append(b)
            inDeg[b] += 1
        
        start = pairs[0][0]
        for i in g.keys():
            if len(g[i]) == inDeg[i]+1:
                start = i
                break

        res = []
        def dfs(x):
            while g[x]:
                y = g[x].pop()
                # 必须先递归后加边
                dfs(y)
                res.append([x, y])
        dfs(start)

        return res[::-1]

if __name__ == "__main__":
    s = Solution()
    pairs = [[1,2],[1,3],[2,1]]
    print(s.validArrangement(pairs))
