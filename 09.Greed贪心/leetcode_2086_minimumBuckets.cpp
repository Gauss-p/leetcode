#include <iostream>
#include <string>
using namespace std;

class Solution {
private:
    int myCount(string s, string tar){
        int res = 0;
        int i=0;
        while (i<=(int)s.size()-(int)tar.size()){
            if (s.substr(i, tar.size()) == tar){
                res++;
                i += tar.size();
            }
            else{
                i++;
            }
        }
        return res;
    }
public:
    int minimumBuckets(string hamsters) {
        string nh = "H"+hamsters+"H";
        if (myCount(nh, "HHH")){
            return -1;
        }
        return myCount(hamsters, "H")-myCount(hamsters, "H.H");
    }
};

int main(){
    Solution s;
    string hamsters = "H..H";
    cout << s.minimumBuckets(hamsters) << endl;
}
