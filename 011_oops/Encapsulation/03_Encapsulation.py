# Q5 (Important Real-world)

# Create a class ATM:

# Private variable: __pin, __balance
# Methods:
# change_pin(old_pin, new_pin)
# withdraw(pin, amount)
# check_balance(pin)

# 👉 Only allow access if PIN is correct

class ATM :
    def __init__(self):
        self.__balance = 4000
        self.__pin = 2151
    
    def withdraw(self,pin,amount):
        if pin == self.__pin :
            if amount <= self.__balance:
                self.__balance -= amount
            else :
                print("In sfent")
        else:
            print("Wrong Pin")
        
    def getBalanc(self,pin):
        if self.__pin == pin:
            print("Curnent balance is ",self.__balance)
        else :
            print("Wrong pin")
        
    def change_pin(self,old_pin,new_pin):
        if self.__pin == old_pin :
            self.__pin = new_pin
        else : 
            print("wrong pin")

    
a1= ATM()
a1.getBalanc(2151)
a1.withdraw(2151,500)
a1.getBalanc(2151)
a1.change_pin(2151,1212)
a1.getBalanc(2151)