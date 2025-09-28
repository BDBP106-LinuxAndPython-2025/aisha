l=input("Enter the string: ").split()
k=input("Enter the character: ")

s=[]
for i in l:
    if i.startswith(k):
        s.append(i)

print(s)