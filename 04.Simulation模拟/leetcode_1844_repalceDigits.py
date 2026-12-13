class Solution:
    def replaceDigits(self, s: str) -> str:
        ns = ''
        for i in range(1, len(s), 2):
            ns += s[i-1]+chr(ord(s[i-1])+int(s[i]))
        return ns+(s[-1] if len(s)&1 else '')

if __name__ == "__main__":
    sl = Solution()
    s = "a1c1e1"
    print(sl.replaceDigits(s))
