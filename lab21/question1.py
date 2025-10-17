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


quad1 = Quadrilateral(12, 32, 44, 33)
print("quad1 is square:", quad1.isSquare())
print("quad1 is rectangle:", quad1.isRectangle())


quad2 = Quadrilateral(88, 97, 88, 97)
print("quad2 is square:", quad2.isSquare())
print("quad2 is rectangle:", quad2.isRectangle())


quad3 = Quadrilateral(52, 52, 52, 52)
print("quad3 is square:", quad3.isSquare())
print("quad3 is rectangle:", quad3.isRectangle())
