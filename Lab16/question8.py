s=input("Enter a sentence").split()
word=input("Enter a word")
count=0
for i in s:
    if i==word:
        count+=1
        print(f'Occurance of word {word} in the sentence is {count}')