
import re

# Sample text (you can replace this with any string)
text = input("Enter text: ")


p = r'^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'


match = re.search(p, text)

if match:
    print("Found email:", match.group())
else:
    print(" No email found.")
