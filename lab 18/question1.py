a=[i for i in range(1,51)]
print(a)
#a(ii)
print (a[1:5]) #start index=1,stop index=5

print (a[3:20:2]) #start index=3, stop index=20, step=2. will print alternate elements from index 3
print (a[::2]) #no start and stop index given,so consider the entire list at steps of 2
print (a[::]) #will print the entire list
print (a[10::2]) #it will start from index 10 till the end with steps of 2
print (a[1:1:1]) #empty list as start and stop index is same
print (a[:0:]) #empty list as stop index is zero
print (a[-7::1]) #start index is -7,so it prints the last 7 index elements in the list.
print (a[-6:]) # start index is -6,so it prints the last 6 index elements in the list.
print (a[-10:-4]) #start index is -10,so it prints the last 6 index elements in the list.

#a(iii)
print (a[::-1])
print (a[::-3])
print (a[:1:-2])
print (a[-1:-1:-1])
print (a[:-5:-1])
print (a[:0:-1])
print (a[:-1:-1])
print (a[0:-5:-1])
print (a[-1:5:-1])
print (a[2:2:-1])
print (a[2:1:-1])
print (a[0:-5])
