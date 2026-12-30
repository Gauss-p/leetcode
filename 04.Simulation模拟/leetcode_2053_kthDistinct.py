from typing import List
from collections import Counter

class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
        cnt = Counter(arr)
        for i in arr:
            if cnt[i] == 1:
                k -= 1
                if k == 0:
                    return i
        return ""

if __name__ == "__main__":
    s = Solution()
    arr = ["d", "b", "c", "b", "c", "a"]
    k = 2
    print(s.kthDistinct(arr, k))
