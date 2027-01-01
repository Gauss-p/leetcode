#include <iostream>
using namespace std;

class Solution {
private:
    int Bad;
public:
    Solution(int bad){
        Bad = bad;
    }

    bool isBadVersion(int n){
        return n>=Bad;
    }

    int firstBadVersion(int n) {
        int l = 1, r = n;
        while (l<=r){
            int mid = (1ll*l+1ll*r)/2;
            if (isBadVersion(mid)){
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
    int n = 5, bad = 4;
    Solution s(bad);
    cout << s.firstBadVersion(n) << endl;
}
