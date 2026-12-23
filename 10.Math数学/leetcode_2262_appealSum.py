from collections import defaultdict

class Solution:
    def appealSum(self, s: str) -> int:
        # 以一个位置i为结尾，若已知字符c在左侧最后出现的位置是pos[c]，那么对于所有的起点处在c及其左侧的范围内的子字符串，字符c对每个子字符串都会对答案贡献1.也就意味着此处应该给答案加上pos[c]+1
        # 每更新一个位置，都更新对应字符最后出现位置，同时维护一个所有下标之和，累加即可得到总答案
        n = len(s)
        res = 0
        pos = defaultdict(int)
        tot = 0
        for i in range(n):
            c = s[i]
            tot += i+1-pos[c]
            pos[c] = i+1
            res += tot
        return res

if __name__ == "__main__":
    sl = Solution()
    s = "abbca"
    print(sl.appealSum(s))
