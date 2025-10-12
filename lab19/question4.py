def f(x): return x%2!=0
list1=[0,1,1,2,3,5,8,13,21,34]
result=list(filter(f,list1))
print(result)