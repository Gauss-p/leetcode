#include <iostream>
#include <unordered_map>
#include <string>
using namespace std;

class Solution {
public:
    long long appealSum(string s) {
        int n = s.size();
        long long res = 0;
        long long tot = 0;
        unordered_map<char, long long> pos;
        for (int i=0; i<n; i++){
            char c = s[i];
            tot += i+1-pos[c];
            pos[c] = i+1;
            res += tot;
        }
        return res;
    }
};

int main(){
    Solution sl;
    string s = "abbca";
    cout << sl.appealSum(s) << endl;
}
