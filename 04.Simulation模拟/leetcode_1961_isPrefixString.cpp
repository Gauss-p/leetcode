#include <iostream>
#include <vector>
#include <string>
using namespace std;

class Solution {
public:
    bool isPrefixString(string s, vector<string>& words) {
        string cur = "";
        for (auto& w : words){
            cur += w;
            if (cur == s){
                return true;
            }
        }
        return false;
    }
};

int main(){
    Solution sl;
    string s = "iloveleetcode";
    vector<string> words = {"i", "love", "leetcode", "apples"};
    cout << sl.isPrefixString(s, words) << endl;
}
