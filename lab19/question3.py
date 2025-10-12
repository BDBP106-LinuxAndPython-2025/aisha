import math
t=(33,34,35)
list1=list([x,x] for x in t)
print(list1)

l=list(map(lambda x: (math.sin(x),math.cos(x)),t))
print(l)
