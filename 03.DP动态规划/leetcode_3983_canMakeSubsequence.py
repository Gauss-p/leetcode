class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        i0, i1 = 0, 0
        for c in t:
            ni0, ni1 = i0, i1

            if i1<n and s[i1] == c:
                ni1 = max(ni1, i1+1)

            if i0<n:
                ni1 = max(ni1, i0+1)

            if i0<n and s[i0] == c:
                ni0 = max(ni0, i0+1)

            i0, i1 = ni0, ni1

            if i0 == n or i1 == n:
                return True
        return False

if __name__ == "__main__":
    sl = Solution()
    s = "cat"
    t = "chat"
    print(sl.canMakeSubsequence(s, t))
