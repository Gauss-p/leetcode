from collections import defaultdict

class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.cnt = 0
        self.discount = 1-(discount/100)
        self.p = defaultdict(int)
        for i in range(len(products)):
            self.p[products[i]] = prices[i]

    def getBill(self, product: list[int], amount: list[int]) -> float:
        res = 0
        self.cnt = (self.cnt+1)%self.n
        curdisc = self.discount if self.cnt == 0 else 1
        for i in range(len(product)):
            res += self.p[product[i]]*amount[i]*curdisc
        return res

if __name__ == "__main__":
    n = 3
    discount = 50
    products = [1,2,3,4,5,6,7]
    prices = [100,200,300,400,300,200,100]
    c = Cashier(n, discount, products, prices)
    orders = [[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]
    for p,a in orders:
        print(c.getBill(p, a))
