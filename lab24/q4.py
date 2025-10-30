import numpy
s=numpy.arange(9).reshape(3,3)
print(s)
s[:,[0,1]]=s[:,[1,0]]
print(s)