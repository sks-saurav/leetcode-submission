class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.productPrice = {pid : price for pid, price in zip(products, prices)}
        self.n = n
        self.pctAfterDiscount = 100-discount
        self.custCount = 0

    def _applyDiscount(self, totalBill):
        return (totalBill * self.pctAfterDiscount ) / 100.0

    def isNthCust(self):
        isnth = False
        self.custCount += 1
        if self.custCount == self.n:
            isnth = True
            self.custCount = 0
        return isnth
        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        totalBill = 0

        for pid, qty in zip(product, amount):
            price = self.productPrice[pid]
            totalBill += (price * qty)

        if self.isNthCust():
            return self._applyDiscount(totalBill)

        return float(totalBill)
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)