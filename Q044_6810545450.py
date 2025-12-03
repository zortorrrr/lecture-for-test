# Name: Kasithat Panya
# Student ID: 6810545450

from math import pi

class Shape:
    def __init__(self, color):
        self.color = color

    def get_area(shape):
        return 0
    

class circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def get_area(self):
        return pi * (self.radius ** 2)
    
class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height
    
class Triangle(Shape):
    def __init__(self, color, base, height):
        super().__init__(color)
        self.base = base 
        self.height = height 
    
    def get_area(self):
        return 0.5 * self.base * self.height
    
shape_type = input("Create (circle/rectangle/triangle): ").lower()

if shape_type == "circle":
    color = input("Enter color: ")
    radius = float(input("Enter radius: "))
    shape = circle(color, radius)

elif shape_type == "rectangle":
    color = input("Enter color: ")
    width = float(input("Enter width: "))
    height = float(input("Enter height: "))
    shape = Rectangle(color, width, height)

elif shape_type == "triangle":
    color = input("Enter color: ")
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    shape = Triangle(color, base, height)

else:
    print("Invalid shape type.")

print(f"Info: Color: {shape.color}, Area: {shape.get_area():.2f}")


    

        