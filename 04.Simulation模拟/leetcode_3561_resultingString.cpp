#include <iostream>
#include <vector>
#include <string>
using namespace std;

class Solution {
private:
    bool check(char a, char b){
        return (abs(a-b)==1 || abs(a-b)==25);
    }
public:
    string resultingString(string s) {
        vector<char> st;
        for (auto& i : s){
            if (st.size()==0 || (!check(i, st.back()))){
                st.push_back(i);
            }
            else{
                st.pop_back();
            }
        }
        string res;
        for (auto& c : st){
            res += c;
        }
        return res;
    }
};

int main(){
    Solution sl;
    string s = "abc";
    cout << sl.resultingString(s) << endl;
}
