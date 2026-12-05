class Solution:
    def resultingString(self, s: str) -> str:
        def dis(a, b):
            return abs(ord(a)-ord(b)) in [1,25]
            
        st = []
        for i in s:
            if (len(st)==0) or (not dis(st[-1], i)):
                st.append(i)
            else:
                st.pop()
        return "".join(st)

if __name__ == "__main__":
    sl = Solution()
    s = "abc"
    print(sl.resultingString(s))
