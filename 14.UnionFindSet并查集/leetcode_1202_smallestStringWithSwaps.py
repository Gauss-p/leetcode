from typing import List
from collections import defaultdict

class UFS:
    def __init__(self, n):
        self.pa = list(range(n))
    
    def find(self, x):
        if self.pa[x] != x:
            self.pa[x] = self.find(self.pa[x])
        return self.pa[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px < py:
            self.pa[py] = px
        else:
            self.pa[px] = py

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        n = len(s)
        ufs = UFS(n)
        for x,y in pairs:
            ufs.union(x, y)
        
        groups = defaultdict(list)
        for i in range(n):
            groups[ufs.find(i)].append(i)
        
        lst = ['']*n
        for pos in groups.values():
            cur = []
            for i in pos:
                cur.append(s[i])
            cur.sort()
            for i,v in enumerate(sorted(pos)):
                lst[v] = cur[i]
        return ''.join(lst)

if __name__ == "__main__":
    sl = Solution()
    s = "dcab"
    pairs = [[0, 3], [1, 2]]
    print(sl.smallestStringWithSwaps(s, pairs))
