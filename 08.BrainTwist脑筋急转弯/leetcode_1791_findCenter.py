from typing import List

class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        # 求前两个的交集即可
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]

if __name__ == "__main__":
    s = Solution()
    edges = [[1, 2], [2, 3], [4, 2]]
    print(s.findCenter(edges))
