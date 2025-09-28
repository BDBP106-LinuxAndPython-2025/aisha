a=input("Enter word: ")
b=input("Enter word: ")

if sorted(a)==sorted(b):
    print("Anagrams")
else:
    print("Not Anagrams")