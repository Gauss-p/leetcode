#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int longestArithmetic(vector<int>& nums) {
        // 从头开始，只要后面位置的相邻两元素差等于最初两元素只差，就将子数组末端点后移
        // 之后，如果左端点和左端点左侧2个位置的元素差值恰好等于子数组公差，就说明数组长度可以扩大到到子数组的长度加2
        // 否则，就只能扩张到整个数组的最左侧；
        // 然后考虑跳过结尾后面一个元素继续寻找相邻差等于子数组公差的元素对，因为这样即可保证最后如果更改了当前结尾右边一个元素后能够和后面选到的元素拼成一个完整的等差子数组
        int n = nums.size();
        int i = 1;
        int res = 0;
        while (true){
            int d = nums[i]-nums[i-1];
            int start = i-1;

            i++;
            while (i<n && nums[i]-nums[i-1] == d){
                i++;
            }

            int length = i-start;
            if (start >= 2 && nums[start]-nums[start-2] == 2*d){
                res = max(res, length+2);
            }
            else{
                res = max(res, i-max(start-1, 0));
            }

            if (i == n){
                return res;
            }
            if (i<n-1 && nums[i+1]-nums[i-1]==2*d){
                int j = i+2;
                while (j<n && nums[j]-nums[j-1] == d){
                    j++;
                }
                res = max(res, j-start);
            }
            else{
                res = max(res, i-start+1);
            }
        }
        return 0;
    }
};

int main(){
    Solution s;
    vector<int> nums = {9,7,5,10,1};
    cout << s.longestArithmetic(nums) << endl;
}
