#include <iostream>
#include <vector>
#include <climits>
using namespace std;

class Solution {
public:
    long long minimumCost(vector<int>& nums, vector<int>& cost, int k) {
        int n = nums.size();
        vector<int> sn(n+1, 0), sc(n+1, 0);
        for (int i=0; i<n; i++){
            sn[i+1] = sn[i]+nums[i];
            sc[i+1] = sc[i]+cost[i];
        }
        vector<long long> f(n+1, LLONG_MAX/2);
        f[0] = 0;
        for (int i=1; i<=n; i++){
            for (int j=0; j<n; j++){
                f[i] = min(f[i], f[j]+1ll*sn[i]*(sc[i]-sc[j])+1ll*k*(sc[n]-sc[j]));
            }
        }
        return f[n];
    }
};

int main(){
    Solution s;
    vector<int> nums = {3, 1, 4};
    vector<int> cost = {4, 6, 6};
    int k = 1;
    cout << s.minimumCost(nums, cost, k) << endl;
}
