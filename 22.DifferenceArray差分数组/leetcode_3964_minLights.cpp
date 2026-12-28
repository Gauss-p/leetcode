#include <iostream>
#include <vector>
using namespace std;

class Solution {
public:
    int minLights(vector<int>& lights) {
        int n = lights.size();
        vector<int> diff(n+1, 0);
        for (int i=0; i<n; i++){
            if (lights[i] > 0){
                int l = max(i-lights[i], 0), r = min(i+lights[i], n-1);
                diff[l]++;
                diff[r+1]--;
            }
        }
        int res = 0, cnt = 0, cur = 0;
        for (int i=0; i<n; i++){
            cur += diff[i];
            if (cur == 0){
                cnt++;
                if (cnt == 3){
                    cnt = 0;
                    res++;
                }
            }
            if ((cur>0 || i==n-1) && cnt){
                cnt = 0;
                res++;
            }
        }
        return res;
    }
};

int main(){
    Solution s;
    vector<int> lights = {0,0,0,0};
    cout << s.minLights(lights) << endl;
}
