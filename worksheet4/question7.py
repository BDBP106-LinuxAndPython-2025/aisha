f = open("IA1-sequence.txt", "r")
print(f.closed)
f.close()
print(f.closed)

"""if "f" is the variable used to open the file,then "print(f.closed)" will be
True if the file has been closed successfully or it will be False.
To close the file after getting False ,"f.close()" will close the file"""