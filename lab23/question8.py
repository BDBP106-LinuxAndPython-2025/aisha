import re

dna = "ATCGCGAATTCAC"


pattern = r"GGACC|GGTCC"

if re.search(pattern, dna):
    print("AvaII site found!")
else:
    print("AvaII site not found.")
