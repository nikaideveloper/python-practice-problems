# एकच method नाव → वेगवेगळ्या classes मध्ये वेगवेगळं काम
# two type in Polymorphism 
# 1) 
# Method Overloading (Python way)

# Python मध्ये direct overloading नाही
# पण default arguments वापरून simulate करतो

class Math:
    def add(self, a, b=0, c=0):
        print(a + b + c)

m = Math()
m.add(5, 10)      # 2 arguments
m.add(5, 10, 15)  # 3 arguments


# 2  Method Overriding (Runtime Polymorphism)

# Child class parent चा method बदलतो

class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()