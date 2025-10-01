#!/user/bin/python3

str = input("enter number")
number= str.split()
l = []
for i in number:
    l.append(float(i))

sum=0
for num in l:
    sum+=num
avg=sum/len(l)
print(avg)
print(sum)
