class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        cur = ""
        for w in words:
            cur += w
            if cur == s:
                return True
        return False

if __name__ == "__main__":
    sl = Solution()
    s = "iloveleetcode"
    words = ["i", "love", "leetcode", "apples"]
    print(sl.isPrefixString(s, words))
