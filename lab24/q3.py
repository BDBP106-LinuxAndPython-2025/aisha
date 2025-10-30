import numpy
a_2d = numpy.array([[1,2,3],[4,5,6],[7,8,9]])
print("original shape:\n", a_2d)
reverse_c=a_2d[::-1]
print("reverse column:\n", reverse_c)

reverse_r=a_2d[:,::-1]
print("reverse row:\n", reverse_r)