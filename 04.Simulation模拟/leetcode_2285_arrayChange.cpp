#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution {
public:
    vector<int> arrayChange(vector<int>& nums, vector<vector<int>>& operations) {
        unordered_map<int, int> mp;
        for (int i=operations.size()-1; i>=0; i--){
            int a = operations[i][0], b = operations[i][1];
            if (mp.count(b)){
                mp[a] = mp[b];
            }
            else{
                mp[a] = b;
            }
        }
        for (int i=0; i<nums.size(); i++){
            nums[i] = mp.count(nums[i])? mp[nums[i]] : nums[i];
        }
        return nums;
    }
};

int main(){
    Solution s;
    vector<int> nums = {1, 2, 4, 6};
    vector<vector<int>> operations = {{1, 3}, {4, 7}, {6, 1}};
    vector<int> res = s.arrayChange(nums, operations);
    for (auto& i : res){
        cout << i << " ";
    }
    cout << endl;
}
