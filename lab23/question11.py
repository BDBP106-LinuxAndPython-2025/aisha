import re


dna = "ACTNGCATRGCTACGTYACGATSCGAWTCG"


pattern = r'[^ATGC]+'
fragments = re.split(pattern, dna)
fragments = [frag for frag in fragments if frag]

print(fragments)
