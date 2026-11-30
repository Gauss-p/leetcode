#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class Cashier {
private:
    int N, cnt;
    double disc;
    unordered_map<int, int> p;

public:
    Cashier(int n, int discount, vector<int>& products, vector<int>& prices) {
        N = n;
        cnt = 0;
        disc = 1.0-discount/100.0;
        for (int i=0; i<products.size(); i++){
            p[products[i]] = prices[i];
        }
    }
    
    double getBill(vector<int> product, vector<int> amount) {
        double res = 0.0;
        cnt = (cnt+1)%N;
        double curdisc = (cnt==0 ? disc : 1.0);
        for (int i=0; i<product.size(); i++){
            res += p[product[i]]*amount[i]*curdisc;
        }
        return res;
    }
};

int main(){
    int n = 3, discount = 50;
    vector<int> products = {1,2,3,4,5,6,7};
    vector<int> prices = {100,200,300,400,300,200,100};
    Cashier c(n, discount, products, prices);
    vector<vector<vector<int>>> orders = {{{1,2},{1,2}},{{3,7},{10,10}},{{1,2,3,4,5,6,7},{1,1,1,1,1,1,1}},{{4},{10}},{{7,3},{10,10}},{{7,5,3,1,6,4,2},{10,10,10,9,9,9,7}},{{2,3,5},{5,3,2}}};
    for (int i=0; i<orders.size(); i++){
        cout << c.getBill(orders[i][0], orders[i][1]) << endl;
    }
}
