import numpy

p=numpy.array([1,2,3])
q=numpy.array([0,10,4])

r=numpy.maximum(p,q)
print(r)

a=numpy.arange(10)
b=numpy.arange(10,20)
c=numpy.max(a)
d=numpy.max(b)
print("the max element=",[c,d])