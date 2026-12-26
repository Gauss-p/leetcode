from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res = []
        for k,v in Counter(bulbs).items():
            if v&1:
                res.append(k)
        return sorted(res)

if __name__ == "__main__":
    s = Solution()
    bulbs = [10,30,20,10]
    print(s.toggleLightBulbs(bulbs))
