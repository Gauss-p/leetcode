#include <iostream>
#include <vector>
#include <climits>
using namespace std;

class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        long long tot = 0;
        for (int i : nums) tot += i;
        int n = nums.size();
        long long mn = LLONG_MAX;
        int indx = 0;
        long long rear = 0;
        for (int i=n-1; i>=0; i--){
            long long cur = i==n-1 ? tot/n : abs(rear/(n-i-1)-(tot-rear)/(i+1));
            if (cur <= mn){
                mn = cur;
                indx = i;
            }
            rear += nums[i];
        }
        return indx;
    }
};

int main(){
    Solution s;
    vector<int> nums = {2, 5, 3, 9, 5, 3};
    cout << s.minimumAverageDifference(nums) << endl;
}
