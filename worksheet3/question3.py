D= dict ([('apple','red'), ('grapes','green'), ('banana','yellow'), ('mango','yellow'), ('pineapple','yellow'),('pear','green'),('litchi','red'),('orange','orange'),('grapes','green')])

for key,value in D.items():
    if value=='green':
        print(key)