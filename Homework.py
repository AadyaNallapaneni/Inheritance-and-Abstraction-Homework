
class Shape:
    def area(self):
        print("Area not defined")


class Rectangle(Shape):
    def __init__(self, l, w):
        self.l = l
        self.w = w

    def area(self):
        return self.l * self.w


class Square(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return self.s * self.s


class Triangle(Shape):
    def __init__(self, b, h):
        self.b = b
        self.h = h

    def area(self):
        return 0.5 * self.b * self.h

class Hexagon(Shape):
    def __init__(self, s):
        self.s = s

    def area(self):
        return 3 * self.s * self.s

print("1.Rectangle  2.Square  3.Triangle  4.Hexagon")
choice = int(input("Enter choice: "))

if choice == 1:
    l = float(input("Length: "))
    w = float(input("Width: "))
    obj = Rectangle(l, w)

elif choice == 2:
    s = float(input("Side: "))
    obj = Square(s)

elif choice == 3:
    b = float(input("Base: "))
    h = float(input("Height: "))
    obj = Triangle(b, h)

elif choice == 4:
    s = float(input("Side: "))
    obj = Hexagon(s)

else:
    print("Invalid choice")
    exit()

print("Area =", obj.area())