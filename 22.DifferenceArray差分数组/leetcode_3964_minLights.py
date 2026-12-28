class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0]*(n+1)
        for i in range(n):
            if lights[i] > 0:
                l, r = max(i-lights[i], 0), min(i+lights[i], n-1)
                diff[l] += 1
                diff[r+1] -= 1
        
        cur, cnt, res = 0, 0, 0
        for i in range(n):
            cur += diff[i]
            if cur == 0:
                cnt += 1
                if cnt == 3:
                    res += 1
                    cnt -= 3
            if (cur > 0 or i == n-1) and cnt:
                res += 1
                cnt = 0
        return res

if __name__ == "__main__":
    s = Solution()
    lights = [0,0,0,0]
    print(s.minLights(lights))
