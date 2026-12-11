#include <iostream>
#include <string>
using namespace std;

class Solution {
public:
    bool canMakeSubsequence(string s, string t) {
        int n = s.size(), m = t.size();
        if (n>m){
            return false;
        }
        int i0 = 0, i1 = 0;
        for (auto& c : t){
            int ni0 = i0, ni1 = i1;
            if (i1<n && c == s[i1]){
                ni1 += 1;
            }
            if (i0<n){
                ni1 = max(ni1, i0+1);
            }
            if (i0<n && c == s[i0]){
                ni0 += 1;
            }
            i0 = ni0;
            i1 = ni1;
            if (i0 == n || i1 == n){
                return true;
            }
        }
        return false;
    }
};

int main(){
    Solution sl;
    string s = "cat", t = "chat";
    cout << sl.canMakeSubsequence(s, t) << endl;
}
