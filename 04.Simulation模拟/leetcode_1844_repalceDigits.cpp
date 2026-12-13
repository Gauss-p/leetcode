#include <iostream>
#include <string>
using namespace std;

class Solution {
public:
    string replaceDigits(string s) {
        string ns;
        for (int i=1; i<s.size(); i+=2){
            ns += s[i-1];
            ns += (s[i-1]+(s[i]-'0'));
        }
        return s.size()&1 ? ns+s.back() : ns;
    }
};

int main(){
    Solution sl;
    string s = "a1c1e1";
    cout << sl.replaceDigits(s) << endl;
}
