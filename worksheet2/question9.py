str = input("enter number")
number= str.split()
l = []
for i in number:
    l.append(float(i))

minimum=l[0]
maximum=l[0]
for num in l:
    if num>maximum:
        maximum=num
    if num<minimum:
        minimum=num
print(minimum)
print(maximum)