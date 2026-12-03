from typing import List
from collections import deque

# 拓扑排序，根据有向图的入度进行排序，相当于按照有向图边的方向确定元素之间的先后顺序
def TopologicalSort(g, inDegree, lst):
    # 先排入度为0的所有点，然后将与这些点相连的所有点的入度都减1，什么时候减为0，什么时候就加入队列中被排序
    q = deque()
    ans = []
    for i in lst:
        if inDegree[i] == 0:
            q.append(i)
    
    while q:
        x = q.popleft()
        ans.append(x)
        for y in g[x]:
            inDegree[y] -= 1
            if inDegree[y] == 0:
                q.append(y)

    if len(ans) < len(lst):
        return None
    return ans

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # 按照本题要求，首先需要将分属不同组的元素之间先后顺序的限制转换为组之间的先后顺序限制，即先按照限制将组之间排好顺序，之后，分别对于每一个组，将组内所有元素同样按照给出的限制进行排序，加入答案连接起来即可
        # 需要注意的是，给出分组中所属组为-1的元素需要每个都单独分到一个组，以保证排序的正确性，否则如果将它们全部归为一组，最终得到的排序就无法满足题目要求

        group_items = [[] for _ in range(m+n)]
        for i,gr in enumerate(group):
            if gr<0:
                group_items[m].append(i)
                group[i] = m
                m += 1
            else:
                group_items[gr].append(i)
        
        # 组之间的图与入度统计
        groupG = [[] for _ in range(m)]
        groupInDeg = [0]*m
        # 元素之间的图与入度统计
        itemG = [[] for _ in range(n)]
        itemInDeg = [0]*n
        for x,b in enumerate(beforeItems):
            gx = group[x]
            for y in b:
                # y要在x的前面，因此相当于y指向x，x入度加1
                gy = group[y]
                if gx != gy:
                    # 分属不同组，则直接映射为组之间的顺序限制
                    groupG[gy].append(gx)
                    groupInDeg[gx] += 1
                else:
                    itemG[y].append(x)
                    itemInDeg[x] += 1
        
        # 先排组
        groupOrder = TopologicalSort(groupG, groupInDeg, list(range(m)))
        if groupOrder is None:
            return []
        
        res = []
        for go in groupOrder:
            # 按组的顺序分别排每个组的元素，连接起来
            curItems = TopologicalSort(itemG, itemInDeg, group_items[go])
            if curItems is None:
                return []
            res += curItems
        return res

if __name__ == "__main__":
    s = Solution()
    n = 8
    m = 2
    group = [-1, -1, 1, 0, 0, 1, 0, -1]
    beforeItems = [[], [6], [5], [6], [3, 6], [], [], []]
    print(s.sortItems(n, m, group, beforeItems))
