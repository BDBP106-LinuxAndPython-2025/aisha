import re


pattern = r'^(0\d{2}|[01]\d{2}|2[0-4]\d|25[0-5])$'

num = input("Enter a 3-digit number: ")

if re.search(pattern, num):
    print("Valid number between 000 and 255.")
else:
    print("Invalid number.")


