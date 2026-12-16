#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        int n = nums.size();
        vector<vector<int>> f(n);
        f[0] = {1,1};
        int res = 1;
        for (int i=1; i<n; i++){
            f[i] = {0,0};
            if (nums[i] >= nums[i-1]){
                f[i][0] = f[i-1][0]+1;
                f[i][1] = f[i-1][1]+1;
            }
            else{
                f[i][0] = 1;
            }
            if (i>=2 && nums[i] >= nums[i-2]){
                f[i][1] = max(f[i][1], f[i-2][0]+2);
            }
            else{
                f[i][1] = max(f[i][1], 2);
            }
            res = max(res, max(f[i-1][0]+1, f[i][1]));
        }
        return res;
    }
};

int main(){
    Solution s;
    vector<int> nums = {1,2,3,1,2};
    cout << s.longestSubarray(nums) << endl;
}
