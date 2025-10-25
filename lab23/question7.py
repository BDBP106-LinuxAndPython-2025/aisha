import re


dna = "ATCGCGAATTCAC"


pattern = "GAATTC"


if re.search(pattern, dna):
    print("EcoRI site found!")
else:
    print("EcoRI site not found.")
