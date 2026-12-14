#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution {
private:
    int m, n;
    unordered_map<int, int> memo;
    int dfs(int i, int j, vector<vector<int>>& Grid){
        if (i<0 || i>=m || j<0 || j>=n || Grid[i][j] == 0){
            return -1;
        }
        int key = i<<10 | j;
        if (memo.count(key)){
            return memo[key];
        }
        return memo[key] = min(dfs(i+1, j-1, Grid), min(dfs(i+1, j, Grid), dfs(i+1, j+1, Grid)))+1;
    }

    int calc(vector<vector<int>>& Grid){
        int res = 0;
        memo = unordered_map<int, int>();
        for (int i=0; i<m; i++){
            for (int j=0; j<n; j++){
                res += max(dfs(i, j, Grid), 0);
            }
        }
        return res;
    }
public:
    int countPyramids(vector<vector<int>>& grid) {
        m = grid.size();
        n = grid[0].size();
        vector<vector<int>> nGrid;
        for (int i=m-1; i>=0; i--){
            nGrid.push_back(grid[i]);
        }
        return calc(grid)+calc(nGrid);
    }
};

int main(){
    Solution s;
    vector<vector<int>> grid = {{0, 1, 1, 0}, {1, 1, 1, 1}};
    cout << s.countPyramids(grid) << endl;
}
