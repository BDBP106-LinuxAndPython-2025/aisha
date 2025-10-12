from functools import reduce
words=[]

for i in range(1,4):
 word = input(f"enter word {i}: ")
 words.append(word)

sentence = reduce(lambda x,y: x + ' ' + y, words)
print(sentence)




