import math
def areaoftriangle(a,b,c):
    if a+b>c and a+c>b and b+c>a:
        s=float((a+b+c)/2)
        area=float(math.sqrt(s*(s-a)*(s-b)*(s-c)))
        return area
a=float(input("Enter the first side of triangle: "))
b=float(input("Enter the second side of triangle: "))
c=float(input("Enter the third side of triangle: "))
area=areaoftriangle(a,b,c)
print("The area of the triangle is ",area)