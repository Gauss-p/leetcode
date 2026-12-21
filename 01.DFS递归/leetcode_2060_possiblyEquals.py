from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        # 分析题目，两个字符串要同源，首先要保证两者长度相同，其次要保证两者除数字之外其他部分字母相对顺序相同。但根据题目的要求不难发现，一个连续的数字可能被拆分成不同的连接方式以至于对应的长度不同。例如"18"可能被拆成"1"和"8"总计表示9个字符，也有可能就直接表示18个字符，因此可以考虑dfs的方式模拟计算所有的可能。
        # 定义dfs(i, j, d)表示将s1[:i]和s2[:j]分别按照某种方式展开并匹配后两个字符串的长度之差，那么递归基就是当i和j分别到达s1和s2的末尾时对应的d是否为0.接下来，如果s1[i]是数字，就说明从i开始的一个连续数字可以分多种情况计入字符串总长度，因此一直循环，将每一种切分情况都考虑，同样，如果s2[j]是数字，就说明从j开始的一个连续数字可以分多种情况计入展开后的总长度，因此再开一个循环全部考虑。需要注意的是，因为d维护的是两个字符串展开后长度之差，因此将s1多展开的长度就应该加到d上面，而s2多展开的长度就应该用d减掉，这样才能在最后直接通过判断d是否等于0确定两者展开后长度是否相同。
        # 需要注意的是，在向后推进过程中，如果d>0，说明当前s1展开的长度比较大，那么只要j还没有到s2的结尾，就可以直接将j继续向后推进，不需要考虑匹配问题，同时d-1。如果d<0，说明当前s2展开的长度比较大，那么只要i还没有到s1结尾，就直接将i继续向后推进，不考虑匹配问题，同时d+1。最后还需要考虑匹配问题，如果两者字符相同且不是数字，即可直接匹配并后移，且d不变。
        n1, n2 = len(s1), len(s2)
        
        @cache
        def dfs(i, j, d):
            if i == n1 and j == n2:
                return d == 0
            
            if i < n1 and s1[i].isdigit():
                k = i
                x = 0
                while k < n1 and s1[k].isdigit():
                    x = x*10+int(s1[k])
                    if dfs(k+1, j, d+x):
                        return True
                    k += 1
                return False
            
            if j < n2 and s2[j].isdigit():
                k = j
                x = 0
                while k < n2 and s2[k].isdigit():
                    x = x*10+int(s2[k])
                    if dfs(i, k+1, d-x):
                        return True
                    k += 1
                return False
            
            if d < 0:
                return i<n1 and dfs(i+1, j, d+1)
            if d > 0:
                return j<n2 and dfs(i, j+1, d-1)
            return i<n1 and j<n2 and s1[i]==s2[j] and dfs(i+1, j+1, 0)
        return dfs(0, 0, 0)

if __name__ == "__main__":
    s = Solution()
    s1 = "internationalization"
    s2 = "i18n"
    print(s.possiblyEquals(s1, s2))
