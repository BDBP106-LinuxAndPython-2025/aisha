class Quadrilateral:
    def __init__(self, side1, side2, side3, side4):
        self.side1 = side1
        self.side2 = side2
        self.side3 = side3
        self.side4 = side4

    def isSquare(self):
        return self.side1 == self.side2 == self.side3 == self.side4

    def isRectangle(self):
        return (self.side1 == self.side3) and (self.side2 == self.side4)


class Square(Quadrilateral):
    def __init__(self, side):

        super().__init__(side, side, side, side)

    def gArea(self):

        return self.side1 ** 2


class Rectangle(Quadrilateral):
    def __init__(self, length, width):

        super().__init__(length, width, length, width)

    def gArea(self):

        return self.side1 * self.side2


sq = Square(22)
print(f"Square sides: {sq.side1}, {sq.side2}, {sq.side3}, {sq.side4}")
print("Is square?", sq.isSquare())
print("Is rectangle?", sq.isRectangle())
print("Area of square:", sq.gArea())

rect = Rectangle(20, 24)
print(f"\nRectangle sides: {rect.side1}, {rect.side2}, {rect.side3}, {rect.side4}")
print("Is square?", rect.isSquare())
print("Is rectangle?", rect.isRectangle())
print("Area of rectangle:", rect.gArea())
