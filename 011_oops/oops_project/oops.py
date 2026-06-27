from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self,brand,color):
        self.brand = brand
        self._color = color
        self.__speed = 0

    def set_speed(self,speed):
        if speed >= 0:
            self.__speed = speed

    def get_speed(self):
        return self.__speed

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def fuel_type(self):
        pass

class Engine:
    def engine_type(self):
        print("This vehicle has an engine")


class Car(Vehicle,Engine):
    def __init__(self,brand,color,model):
        super().__init__(brand,color)
        self.model = model

    def start(self):
         print(f"{self.brand} Car starts with push button")

    def fuel_type(self):
        print("Car use petrol")

class ElectricCar(Vehicle):
    def __init__(self,brand,color,battery):
        super().__init__(brand,color)
        self.battery = battery

    def start(self):
        print(f"{self.brand} Electric Car starts silently ⚡")

    def fuel_type(self):
        print("Electric Car uses Battery")

class Bike(Vehicle):

    def start(self):
        print(f"{self.brand} Bike starts with kick or self")

    def fuel_type(self):
        print("Bike uses Petrol")


def vehicle_info(vehicle):
    vehicle.start()
    vehicle.fuel_type()


car1 = Car("BMW", "Black", "X5")
ev1 = ElectricCar("Tesla", "White", "100kWh")
bike1 = Bike("Honda", "Red")

print("/n***********Car**********")
car1.set_speed(200)
print(car1.get_speed())
car1.start()
car1.fuel_type()
car1.engine_type()

print("/n***********EV car**********")
ev1.set_speed(180)
ev1.get_speed()
ev1.start()



print("/n***********Bike**********")

bike1.set_speed(80)
bike1.get_speed()


print("\n--- Vehicle Info ---")
vehicle_info(car1)
vehicle_info(ev1)
vehicle_info(bike1)