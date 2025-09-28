A=input("enter strings: ")
n=len(A)
q=[]
for i in range(n):
    for j in range(i+1,n):
        if A[i]==A[j] and A[i] not in q:
            print(A[i], end='')