a=input("Enter the number: ").split()
k=int(input("Enter k value: "))
n=len(a)
count=0
for i in range(n):
    for j in range(i+1,n):
        if a[i]==a[j]:
            count+=1
            if count>k:
                print(a[i])
            else:
                print(f'The number of occurences in {a} is {count}')

