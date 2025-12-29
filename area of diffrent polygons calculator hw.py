class Square:
    def __init__(self, s):
        self.s = s
    def area(self):
        return self.s * self.s

class Rectangle:
    def __init__(self, l, b):
        self.l = l
        self.b = b
    def area(self):
        return self.l * self.b

print(Square(4).area())
print(Rectangle(5, 3).area())
