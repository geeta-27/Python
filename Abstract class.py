# Abstract Class: A class that cannot be instantiated on its own; Meant to be subclassed.
#                 They can contain abstract methods, which are declared but have no implementation.
# Abstract class benefits: 1. prevents instantiation of class itself
#                          2. Requires children to use inherited abstract methods


from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def go(self):
        pass
    def stop(self):
        pass

class Car(Vehicle):
    def go(self):
        print("You drive the Car!")
    def stop(self):
        print("You stop the Car!")

car=Car()
car.go()
car.stop()


class MotorCycle(Vehicle):
    def go(self):
        print("You ride the MotorCycle!")
    def stop(self):
        print("You stop the MotorCycle!")

motorcycle= MotorCycle()
motorcycle.go()
motorcycle.stop()

class Boat(Vehicle):
    def go(self):
        print("You sail the Boat!")
    def stop(self):
        print("You anchor the Boat!")
boat=Boat()
boat.go()
boat.stop()