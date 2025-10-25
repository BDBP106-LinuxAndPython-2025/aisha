import re


text = "My email id is aishak9@gmail.com, 255hsbd002@ibab.ac.in"

email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'


emails = re.findall(email_pattern, text)


unique_emails = set(emails)
print("Unique email addresses found:")
for email in unique_emails:
    print(email)
