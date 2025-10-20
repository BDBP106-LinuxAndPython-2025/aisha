
sequences=["ATGC","GGCC","AATT","GCGC"]
At_content=[ (seq.count('A')+ seq.count('T')/len(seq) *100) for seq in sequences]
print(At_content)
