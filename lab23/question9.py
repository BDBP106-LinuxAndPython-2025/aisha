import re

dna = "ATCGCGAATTCAC"


pattern = r'G[CATG]CGC'


if re.search(pattern, dna):
    print("BisI site found!")
else:
    print("BisI site not found.")
