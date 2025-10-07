# Polymorphism: In greek word that means have many forms or faces
#               poly = many
#               morph = form
#
#               TWO WAYS TO ACHIEVE POLYMORPHISM
#               1. Inheritance : An object could be treated of the same type as a parent class
#               2.Duck typing = Object must be necessary attributes/methods

from abc import ABC, abstractmethod

class Shapes:

    @abstractmethod
    def area(self):
        pass

class Circle(Shapes):
    def __init__(self, radius):
        self.radius=radius

    def area(self):
        return 2** self.radius

class Triangle(Shapes):
    def __init__(self, base, height):
        self.base=base
        self.height=height

    def area(self):
        return (self.base* self.height)/2

class Square(Shapes):
    def __init__(self, side):
        self.side=side

    def area(self):
        return 2** self.side

class Pizza(Circle):
    def __init__(self, toppings, radius):
        self.toppings=toppings
        super().__init__(radius)


shapes=[Circle(5), Triangle(10, 12), Square(10), Pizza("Olive", 5)]

for shape in shapes:
    print(f"{shape.area()} Cm^2")
