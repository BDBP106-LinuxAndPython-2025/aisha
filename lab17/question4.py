


test_dict= {"Gfg":[5,7,7,7,7], "is":[6,7,7,7], "Best":[9,9,6,5,5]}

def unique(key):
    return len(set(test_dict[key]))
max_unique=max(test_dict, key=unique)
print(max_unique)




