a=int(input("Enter the first side of triangle: "))
b=int(input("Enter the second side of triangle: "))
c=int(input("Enter the third side of triangle: "))

if (a==b==c):
    print("Equilateral triangle")
elif (a==b or a==c or b==c):
    print("Isosceles triangle")
elif (a!=b or a!=c or b!=c):
    print("Scalene triangle")

# the first side of triangle: 34
# the second side of triangle: 56
# the third side of triangle: 77
#Scalene triangle