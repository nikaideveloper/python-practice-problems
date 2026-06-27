# in python 3 type of accesecc levels 

# 1 public 

class stu:
    
    def __init__(self):
        self.name = "Nikhil"

s1 = stu()
print(s1.name)


# protected (-)
class stu2:
    def __init__(self):
        self._name = "Nikhil Gadalk"
        self.age = 22


class emp(stu2):
    def say_Hello(self):
        print("Hii",self._name,self.age)
    


s2=stu2()
print(s2._name) # but not use 

e1= emp()
e1.say_Hello()


# privaet (_ _)


class A:
    def __init__(self):
        self.__name = "Ram Patile"

a =A()
print(a.__name)