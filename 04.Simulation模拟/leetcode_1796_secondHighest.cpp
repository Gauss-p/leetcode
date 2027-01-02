#include <iostream>
#include <string>
using namespace std;

class Solution {
public:
    int secondHighest(string s) {
        int a = -1, b = -1;
        for (auto& c : s){
            if (c >= '0' && c <= '9'){
                int cur = c-'0';
                if (cur > b){
                    a = b;
                    b = cur;
                }
                else if (cur < b && cur > a){
                    a = cur;
                }
            }
        }
        return a;
    }
};

int main(){
    Solution sl;
    string s = "dfa12321afd";
    cout << sl.secondHighest(s) << endl;
}
