import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
        print(f"Circle created with radius: {self.radius}")

    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius

try:
    radius_input = float(input("Enter the radius of the circle: "))
    if radius_input < 0:
        print("Radius cannot be negative. Please enter a non-negative value.")
    else:
        my_circle = Circle(radius_input)

        circle_area = my_circle.area()
        circle_perimeter = my_circle.perimeter()

        print(f"\nArea of the circle: {circle_area:.2f}")
        print(f"Perimeter of the circle: {circle_perimeter:.2f}")
except ValueError:
    print("Invalid input. Please enter a numerical value for the radius.")