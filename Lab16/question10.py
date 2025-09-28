n=int(input("Enter the number: "))
L= []
for i in range(n):
    num=int(input(f"Enter the number{i+1}: "))
    L.append(num)

    print("Even numbers are: ")
    for num in L:
        if num%2==0:
            print(num)