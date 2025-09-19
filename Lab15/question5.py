n=int(input("enter a coefficient of x"))
a=int(input("enter a coefficient of x^2"))
c=int(input("enter a constant"))

import cmath
discriminant=(n**2)-(4*a*c)
x=((n + cmath.sqrt(discriminant))/2*a)
y=((n - cmath.sqrt(discriminant))/2*a)
print(f' the 1st root of equation is: {x}')
print(f' the 2nd root of equation is: {y}')

