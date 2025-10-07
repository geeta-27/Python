# Super() = Function used in a child class to call methods from a parent class (Super class)
#           Allows you to extend the functionality of the inherited methods

class Shapes:
    def __init__(self, color, is_filled):
        self.color=color
        self.is_filled=is_filled

    def describe(self):
            print(f"It is {self.color} and {"filled" if self.is_filled else "not filled"}")

class Circle(Shapes):
    def __init__(self, radius):
        super().__init__(color="Red", is_filled=True)
        self.radius=radius
        
    def describe(self):
            print(f"The radius color is {self.color} is filled = {self.is_filled} of the circle is : {3.14*self.radius* self.radius}")
            super().describe()

class Triangle(Shapes):
    def __init__(self, length, breadth):
        super().__init__(color="Blue", is_filled=True)
        self.length=length
        self.breadth=breadth

    def describe(self):
        print(f"The area and color is {self.color} is filled = {self.is_filled} of the triangle is {(self.length*self.breadth)/2}")
        super().describe()
class Square(Shapes):
    def __init__(self, width):
        super().__init__(color="Yellow", is_filled=True)
        self.width=width

        def describe(self):
            print(f"The area color is {self.color} is filled = {self.is_filled} of the Square is {self.width * self.width}")
            super().describe()

circle=Circle(radius=5)
triangle=Triangle(length=10,breadth=20)
print(circle.radius)
circle.describe()
triangle.describe()


