#include <iostream>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;

class Solution {
public:
    vector<int> toggleLightBulbs(vector<int>& bulbs) {
        unordered_map<int, int> cnt;
        for (int i : bulbs) cnt[i]++;
        vector<int> res;
        for (auto& kv : cnt){
            if (kv.second&1){
                res.push_back(kv.first);
            }
        }
        sort(res.begin(), res.end());
        return res;
    }
};

int main(){
    Solution s;
    vector<int> bulbs = {10,30,20,10};
    vector<int> res = s.toggleLightBulbs(bulbs);
    for (auto& i : res){
        cout << i << " ";
    }
    cout << endl;
}
