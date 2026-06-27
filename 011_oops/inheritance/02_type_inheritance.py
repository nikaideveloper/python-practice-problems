 # in python 5 type if inheritance  

 # 1) is singel inheritance 
 # one parent one child

class father:
    carname = "bmw"
   
    def money(self):
        print("father money")

class son(father):
    bikename = "ktm"

    def hotel(self):
        print("son hotel")


obj = son()
obj.money()
obj.hotel()

print(obj.bikename)
print(obj.carname)


# 2) muiltiple inheritance 
# one chils muilitiple parent

class father:

    def skillfather(self):
        print("Father skill")

class mother:

    def skillmother(self):
        print("mother skill")

class child(father,mother):
    
    def skillchild(self):
        print("child skill")

obj1 = child()
obj1.skillfather()
obj1.skillmother()
obj1.skillchild()


# 3) multiplevel 
# chaning 

class Grandfather: 
    def land(self):
        print("Grandfather land")

class myfather(Grandfather):
    def hows(self):
     print("my father hows")

class myson(myfather):
    def car(self):
        print("son car")

obj2=myson()
obj2.land()
obj2.hows()
obj2.car()


# 4) Hierarchical Inheritance

# एक parent → multiple child classes

class A:
    def show(self):
        print("A")

class B(A):
    pass

class C(A):
    pass

b = B()
c = C()
b.show()
c.show()


class School:
    def func1(self): print("In School.")

class Student1(School):
    def func2(self): print("In Student 1.")

class Student2(School):
    def func3(self): print("In Student 2.")

class Result(Student1, Student2):
    def func4(self): print("In Result.")

obj = Result()
obj.func1() # Inherited from School via Student1/Student2
