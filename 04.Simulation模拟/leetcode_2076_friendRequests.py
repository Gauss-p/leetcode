from typing import List

class UFS:
    def __init__(self, n):
        self.pa = list(range(n))
    
    def find(self, x):
        if self.pa[x] != x:
            self.pa[x] = self.find(self.pa[x])
        return self.pa[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px != py:
            self.pa[py] = px

class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        ufs = UFS(n)
        res = []
        for x,y in requests:
            px, py = ufs.find(x), ufs.find(y)
            flag = True
            for u,v in restrictions:
                pu, pv = ufs.find(u), ufs.find(v)
                if (px==pu and py==pv) or (px==pv and py==pu):
                    flag = False
                    break
            res.append(flag)
            if flag:
                ufs.union(x, y)
        return res

if __name__ == "__main__":
    s = Solution()
    n = 3
    restrictions = [[0, 1]]
    requests = [[0, 2], [2, 1]]
    print(s.friendRequests(n, restrictions, requests))
