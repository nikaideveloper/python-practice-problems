# Create a class Employee:

# Private variable: __salary
# Methods:
# set_salary(salary) (salary must be > 10000)
# get_salary()

# 👉 Try setting invalid salary and check result 

class Employee:
    def __init__(self):
        self.__salary = 5000
        
    @property    
    def salary(self):
        print("Salary is ",self.__salary)

    @salary.setter
    def salary(self,new_salary):
        if new_salary > 10000:
            self.__salary += new_salary
        else :
              print("Salary too low")


e1= Employee()
e1.salary = 15000
e1.salary