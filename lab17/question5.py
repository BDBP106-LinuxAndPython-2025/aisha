sentence= "Today is is a friday"
words=sentence.split()
sets=set()

result=[]
for word in words:
    if word not in sets:
        sets.add(word)
        result.append(word)


print(result)
