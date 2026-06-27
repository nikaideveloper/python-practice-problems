class myException(Exception):
    def __init__(self,message):
       pass


class Bank :
    def __init__(self, balance):
        self.balance = balance

    def withdrow(self,amount):
        if amount > self.balance :
            raise myException("Amoint is big")
        if amount < 0 :
            raise myException("Amount is not negatve")
        
        self.balance = self.balance - amount

    def get_balance(self):
        return self.balance

try :
     obj = Bank(1000)
     obj.withdrow(2000)
     obj.withdrow(200)
     print(obj.get_balance())

except Exception as e:
    print(e)