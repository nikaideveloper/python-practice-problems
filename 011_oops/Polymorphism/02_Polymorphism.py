class Payment:
    def pay(self):
        print("Processing payment")

class UPI(Payment):
    def pay(self):
        print("Pay using UPI")

class Card(Payment):
    def pay(self):
        print("Pay using Card")

class Cash(Payment):
    def pay(self):
        print("Pay using Cash")

# polymorphism
for p in [UPI(), Card(), Cash()]:
    p.pay()