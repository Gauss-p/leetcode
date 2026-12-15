#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution {
public:
    vector<vector<int>> findFarmland(vector<vector<int>>& land) {
        int m = land.size(), n = land[0].size();
        vector<vector<int>> grid(m, vector<int>(n, -1));
        unordered_map<int, int> mp;
        for (int i=0; i<m; i++){
            for (int j=0; j<n; j++){
                if (land[i][j] == 0) continue;
                grid[i][j] = i*n+j;
                if (j>0 && land[i][j-1]==1){
                    grid[i][j] = grid[i][j-1];
                }
                if (i>0 && land[i-1][j]==1){
                    grid[i][j] = grid[i-1][j];
                }
                mp[grid[i][j]] = i*n+j;
            }
        }
        vector<vector<int>> res;
        for (auto& kv : mp){
            res.push_back({kv.first/n, kv.first%n, kv.second/n, kv.second%n});
        }
        return res;
    }
};

int main(){
    Solution s;
    vector<vector<int>> land = {{1, 0, 0}, {0, 1, 1}, {0, 1, 1}};
    vector<vector<int>> res = s.findFarmland(land);
    for (auto& i : res){
        for (auto& j : i){
            cout << j << " ";
        }
        cout << endl;
    }
}
