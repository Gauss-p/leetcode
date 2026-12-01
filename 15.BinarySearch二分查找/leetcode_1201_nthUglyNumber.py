from math import gcd

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = a*b//gcd(a, b)
        bc = b*c//gcd(b, c)
        ac = a*c//gcd(a, c)
        abc = ab*c//gcd(ab, c)
        def check(mid):
            cnt = mid//a+mid//b+mid//c
            cnt -= mid//ab+mid//ac+mid//bc
            cnt += mid//abc
            return cnt >= n
            
        l, r = 0, 2*(10**9)
        while l<=r:
            mid = (l+r)//2
            if check(mid):
                r = mid-1
            else:
                l = mid+1
        return l

if __name__ == "__main__":
    s = Solution()
    n, a, b, c = 3, 2, 3, 5
    print(s.nthUglyNumber(n, a, b, c))
