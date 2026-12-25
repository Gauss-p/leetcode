#include <iostream>
using namespace std;

class Solution {
public:
    int flipLights(int n, int presses) {
        if (presses == 0){
            return 1;
        }
        if (n == 1){
            return 2;
        }
        if (n == 2){
            return (presses == 1 ? 3 : 4);
        }
        return (presses == 1 ? 4 : (presses == 2 ? 7 : 8));
    }
};

int main(){
    Solution s;
    int n = 1, presses = 1;
    cout << s.flipLights(n, presses) << endl;
}
