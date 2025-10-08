#3a
a=[i for i in range(1,51) ]

b=','.join([str(i) for i in a])
print(b)
#3b
c='.'.join([str(i) for i in a])
print(c)
#3c
d='-'.join([str(a) for i in a])
print(d)
#3d
a1='\n'.join(f"{i} {i**2}" for i in range(1,51))
print(a1)

#3(ii)
n=['aisha khan','hims shivom','isha prashant','aheli biswas','anchal kumari','ishita badola','himi s','huma khan','hera khan','afsha khan']
upper=[name.upper() for name in n]
print(upper)

swap=[' '.join(name.split() [::-1]) for name in n]
print(swap)

join=[(name.split() [0].capitalize() + name.split()[1].capitalize()) for name in n]
print(join)

#3(iii)
sentence="she sells sea shells that she collects from the sea floor"
words=[word for word in sentence.split()]

longest_word=max(words,key=len) #key=len will check the wordlength instead of alphabetical order
print(longest_word)

#3(iv)
words=[word for word in sentence.split()]
repeated=[word for word in set(words) if words.count(word) > 1]
print(repeated)

