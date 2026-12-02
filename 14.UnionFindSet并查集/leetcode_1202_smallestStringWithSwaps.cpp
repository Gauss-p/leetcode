#include <iostream>
#include <vector>
#include <unordered_map>
#include <algorithm>
using namespace std;

class UFS{
private:
    vector<int> pa;
public:
    UFS(int n){
        for (int i=0; i<n; i++){
            pa.push_back(i);
        }
    }

    int find(int x){
        if (pa[x] != x){
            pa[x] = find(pa[x]);
        }
        return pa[x];
    }

    void merge(int x, int y){
        int px = find(x), py = find(y);
        if (px < py){
            pa[py] = px;
        }
        else{
            pa[px] = py;
        }
    }
};

class Solution {
public:
    string smallestStringWithSwaps(string s, vector<vector<int>>& pairs) {
        int n = s.size();
        UFS ufs(n);
        for (auto& i : pairs){
            ufs.merge(i[0], i[1]);
        }

        unordered_map<int, vector<int>> groups;
        for (int i=0; i<n; i++){
            groups[ufs.find(i)].push_back(i);
        }

        for (auto& kv : groups){
            vector<int> pos = kv.second;
            sort(pos.begin(), pos.end());
            vector<char> cur;
            for (int i : pos){
                cur.push_back(s[i]);
            }
            sort(cur.begin(), cur.end());
            for (int i=0; i<cur.size(); i++){
                s[pos[i]] = cur[i];
            }
        }
        return s;
    }
};

int main(){
    Solution sl;
    string s = "dcab";
    vector<vector<int>> pairs = {{0, 3}, {1, 2}};
    cout << sl.smallestStringWithSwaps(s, pairs) << endl;
}
