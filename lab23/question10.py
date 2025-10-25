import re
dna = "ATCGCGYAATTCAC"

pattern = r'[^ATGC]'


ambiguous = re.findall(pattern, dna)


if ambiguous:
    print("Ambiguous bases found:", ambiguous)
else:
    print("No ambiguous bases found.")
