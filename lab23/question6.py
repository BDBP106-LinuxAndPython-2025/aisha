import re

text = input("Enter text: ")

def mask(match):
    email = match.group()
    name, domain = email.split('@')
    if len(name) > 2:
        name = name[0] + '*' * (len(name)-2) + name[-1]
    else:
        name = name[0] + '*'
    return name + '@' + domain

masked = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', mask, text)
print("\nMasked text:\n", masked)
