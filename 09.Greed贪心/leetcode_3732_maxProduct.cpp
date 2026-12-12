#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        sort(nums.begin(), nums.end());
        return max(abs(1ll*nums[0]*nums.back()), max(abs(1ll*nums[0]*nums[1]), abs(1ll*nums.back()*nums[nums.size()-2])))*100000;
    }
};

int main(){
    Solution s;
    vector<int> nums = {-5, 7, 0};
    cout << s.maxProduct(nums) << endl;
}
