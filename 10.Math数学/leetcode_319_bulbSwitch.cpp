#include <iostream>
#include <cmath>
using namespace std;

class Solution {
public:
    int bulbSwitch(int n) {
        return (int)sqrt(n);
    }
};

int main(){
    Solution s;
    int n = 3;
    cout << s.bulbSwitch(n) << endl;
}
