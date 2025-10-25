import re

s= r'^(25[0-5]\d|2[0-4]\d|1\d{2}|[1-9]\d)$'
num = input("Enter a  number: ")

if re.fullmatch(s,num):
    print("Valid number between 0 and 255.")
else:
    print("Invalid number.")
