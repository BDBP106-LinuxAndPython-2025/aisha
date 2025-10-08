a=[i for i in range(1,51)]
print (a)
#a(iii)
print (a[::-1]) #no start and stop index, so it will print the entire list from the last index as it is -1
print (a[::-3]) #starting from the last index with step of -3
print (a[:1:-2]) #with step of -2,print alternate elements starting from the end index to 1
print (a[-1:-1:-1]) #blank as start and stop is same
print (a[:-5:-1]) #prints the last four elements of the list
print (a[:0:-1]) #starts from end till the first element
print (a[:-1:-1]) #blank as the start element and stop element is -1
print (a[0:-5:-1]) #blank because start is zero and end is -5,which does not exist when we start from 0
print (a[-1:5:-1]) #starts with length of a -1 till 5
print (a[2:2:-1]) #blank as start and stop is same
print (a[2:1:-1]) #prints the element at index 2
print (a[0:-5]) #starts from index 0 till length(a)-1

#a(iv)
print (a[1::2]) #start at index one till the end with the step of 2. this will give all even numbers

b=[i for i in range(1,11) ] + [j for j in range(36,51,2)]
print (b)