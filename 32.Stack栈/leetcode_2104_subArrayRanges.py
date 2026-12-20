from typing import List

class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        res = 0
        st = [-1]
        for i,v in enumerate(nums+[-10**18]):
            while len(st)>1 and nums[st[-1]] > v:
                j = st.pop()
                res -= nums[j]*(j-st[-1])*(i-j)
            st.append(i)
        
        st = [-1]
        for i,v in enumerate(nums+[10**18]):
            while len(st)>1 and nums[st[-1]] <= v:
                j = st.pop()
                res += nums[j]*(j-st[-1])*(i-j)
            st.append(i)
        return res

        # for i in range(n):
        #     mn = 10**18
        #     mx = -10**18
        #     for j in range(i, n):
        #         mn = min(mn, nums[j])
        #         mx = max(mx, nums[j])
        #         res += mx-mn
        # return res

if __name__ == "__main__":
    s = Solution()
    nums = [1,2,3]
    print(s.subArrayRanges(nums))
