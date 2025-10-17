def checkList(lst, index):
    try:
        print(f"Element at index {index}:", lst[index])
    except IndexError:
        print("Error: Index is out of range.")
    except TypeError:
        print("Error: Invalid type for list or index.")




checkList([10, 20, 30, 40], 2)
checkList("bdb", 1)
checkList(True, 0)
checkList("Hi", 5)
