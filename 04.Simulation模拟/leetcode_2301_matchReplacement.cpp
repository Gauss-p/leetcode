#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;

class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        unordered_map<int, unordered_set<int>> mp;
        for (auto& m : mappings){
            mp[m[0]].insert(m[1]);
        }
        string cur;
        int n = sub.size();
        for (int i=0; i<s.size(); i++){
            cur += s[i];
            if (i<n-1){
                continue;
            }
            bool flag = true;
            for (int j=0; j<n; j++){
                if (sub[j] != cur[j] && mp[sub[j]].count(cur[j]) == 0){
                    flag = false;
                    break;
                }
            }
            if (flag){
                return true;
            }
            cur = cur.substr(1);
        }
        return false;
    }
};

int main(){
    Solution sl;
    string s = "fool3e7bar";
    string sub = "leet";
    vector<vector<char>> mappings = {{'e', '3'}, {'t', '7'}, {'t', '8'}};
    cout << sl.matchReplacement(s, sub, mappings) << endl;
}
