# tow type of constructor 
# Default 
# parmetrezied 

# 🔹 1. Default Constructor

# 👉 A default constructor does not take extra parameters (only self).

# 💻 Example:
class Student:
    def __init__(self):
        self.name = "Unknown"
        self.age = 0

s1 = Student()
print(s1.name, s1.age)


# 2. Parameterized Constructor

# 👉 A parameterized constructor takes values from the user.

# 💻 Example:
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Nikhil", 22)
print(s1.name, s1.age)
