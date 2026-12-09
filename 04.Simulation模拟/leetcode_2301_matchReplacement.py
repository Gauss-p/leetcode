class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = set(map(tuple, mappings))
        cur = ''
        n = len(sub)
        for i in range(len(s)):
            cur += s[i]
            if i<n-1:
                continue
            flag = True
            for j in range(n):
                if sub[j] != cur[j] and (sub[j], cur[j]) not in mp:
                    flag = False
                    break
            if flag:
                return True
            cur = cur[1:]
        return False

if __name__ == "__main__":
    sl = Solution()
    s = "fool3e7bar"
    sub = "leet"
    mappings = [["e", "3"], ["t", "7"], ["t", "8"]]
    print(sl.matchReplacement(s, sub, mappings))
