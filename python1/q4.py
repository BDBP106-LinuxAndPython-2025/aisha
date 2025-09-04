#input real numbers a,b and c for coefficients of the quadratic equation

import cmath

a=1
b=2
c=12
r1=(-b+(cmath.sqrt((b*b)-(4*a*c)))/2*a)
r2=(-b-(cmath.sqrt((b*b)-(4*a*c)))/2*a)

print(r1)
print(r2)

