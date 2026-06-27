# 3. Method Call Using super()
class parent:
    def show(self):
        print("parent method")

class child(parent):
    def show(self):
        super().show()
        print("child method")

obj = child()
obj.show()

# 1. Basic Example (Constructor Call)

class p1:
    def __init__(self,name):
        self.name = name

    def showname(self):
        print(self.name)

class c1(p1):
    def __init__(self,name,age):
        super().__init__(name)
        self.age = age

    def showinfo(self):
        print(self.name, self.age)

obj1 = c1("Nikhil",22)
obj1.showinfo()



# Real-Life Example (Employee System)
 
class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def showinfo(self):
        print(f"Employee name is {self.name} and salary is {self.salary}")

class Developer(Employee):
    def __init__(self,name,salary,langage):
        super().__init__(name,salary)
        self.langage=langage

    def showinfo(self):
        super().showinfo()
        print("Employee lagaveage is", self.langage)

empy = Developer("Nikhil",40000,"python")
empy.showinfo()