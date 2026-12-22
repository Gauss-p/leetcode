#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
using namespace std;

class Solution {
public:
    int minDeletion(string s, int k) {
        vector<int> cnt(26, 0);
        for (auto& c : s){
            cnt[c-'a']++;
        }
        sort(cnt.begin(), cnt.end(), greater<int>());
        int res = 0;
        for (int i=k; i<cnt.size(); i++){
            res += cnt[i];
        }
        return res;
    }
};

int main(){
    Solution sl;
    string s = "abc";
    int k = 2;
    cout << sl.minDeletion(s, k) << endl;
}
