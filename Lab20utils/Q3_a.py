
f = open("stringmatrix.dat", "w")   # Manually open the file
ascii_code = 65                     # ASCII code for 'A'
for row in range(3):                # 3 rows
    elements = []
    for col in range(4):            # 4 columns
        elements.append(chr(ascii_code))
        ascii_code += 1
    f.write(' '.join(elements) + "\n")
f.close()                           # Manually close the file