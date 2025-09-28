l = input("Enter the set of numbers ")
for i in range(len(l)):

    el = (input("Element to remove: "))

    new = []
    for num in l:
        if num != el:
            new.append(num)

    print(new)
