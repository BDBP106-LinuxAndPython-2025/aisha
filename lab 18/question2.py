a=sum([i for i in range(1,51) ])
print (a)

b=([n for n in range(2,51) if all(n%i!=0 for i in range(2,int(n**0.5)+1))])
print(b)
a1=list(range(1,51))
c=[]
i=0
while True:
  if a1[i] in b:
      c.append(a1[i])
  i+=1
  if i>=len(a1):
    break
print(c)







