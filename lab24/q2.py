import numpy
ab=numpy.array ([0,1,2,3,4,5,6,7,8,9])
#print(ab)

#2(ii)
boo=numpy.random.choice([True,False],size=(3,3))
#print(boo)

#iii
arr=numpy.arange(10)
arr = numpy.array([x for x in arr if x % 2 == 1])
#print(arr)

#iv
ar=numpy.array([2,3,4,5,6,7,8,9,1,10,22,23,25,77,99,8,66,20,30,29])
print(ar)
r=ar.reshape(4,5)
print(r)

#v
a=numpy.array([0,1,2,3,4,5,6,7,8,9])
b=numpy.array([1,1,1,1,1,1,1,1,1,1])
print(numpy.hstack((a,b)))

#vi
aa=numpy.arange(1,101)
print(aa)

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

bb=numpy.array([x for x in range(2, 1000) if is_prime(x)][:100])
#print(numpy.intersect1d(aa,bb))
print(bb)


#vii
print(numpy.setdiff1d(aa,bb))

#viii

indices = numpy.where(aa == bb)


print( indices)
print("Common elements:", aa[indices])

#ix
subset = aa[(aa > 5) & (aa < 20)]
print(f'subset:',subset)





