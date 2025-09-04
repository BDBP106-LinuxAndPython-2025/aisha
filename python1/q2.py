>>> a=1
>>> b=2
>>> c=4
>>> a and b
2
>>> b and c
4
>>> not a<b or c>b
True
>>> type(complex(a,b+c).real) is int
False
#and compares and give the highest value.
#or gives the first value
#not 1<2 or 4>2. even though the second is true,i.e, 4>2, it is still giving the output true for not true condition
#type is not integer,it is touple.
