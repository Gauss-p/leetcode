#include <iostream>
#include <algorithm>
using namespace std;

class Solution {
private:
    long long ab, bc, ac, abc, N, A, B, C;
    bool check(int mid){
        int cnt = mid/A+mid/B+mid/C;
        cnt -= mid/ab+mid/bc+mid/ac;
        cnt += mid/abc;
        return cnt>=N;
    }
public:
    int nthUglyNumber(int n, int a, int b, int c) {
        A = a;
        B = b;
        C = c;
        N = n;
        ab = 1ll*a*b/__gcd(a, b);
        bc = 1ll*b*c/__gcd(b, c);
        ac = 1ll*a*c/__gcd(a, c);
        abc = ab*c/__gcd(ab, 1ll*c);
        long long l = 0, r = 2e9;
        while (l<=r){
            long long mid = (l+r)>>1;
            if (check(mid)){
                r = mid-1;
            }
            else{
                l = mid+1;
            }
        }
        return l;
    }
};

int main(){
    Solution s;
    int n = 3, a = 2, b = 3, c = 5;
    cout << s.nthUglyNumber(n, a, b, c) << endl;
}
