from abc import ABC,abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass
    @abstractmethod
    def speed(self):
        pass


class BMW(Vehicle):
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color

    def start(self):
         print(f"{self.brand} Start with key")
           

    def speed(self):
            print(f"{self.brand} speed is 160 ++")


class TATA(Vehicle):
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color

    def start(self):
         print(f"{self.brand} Start with key")
           

    def speed(self):
            print(f"{self.brand} speed is 120 ++")


b1=BMW("BMW","Red")
b1.start()
b1.speed()

t1 = TATA("TATA","Blue")
t1.start()
t1.speed()