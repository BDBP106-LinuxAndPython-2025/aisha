import csv
import re


def is_valid_email(email):

    pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
    return re.fullmatch(pattern, email) is not None


def check_csv_line(csv_line):


    reader = csv.reader([csv_line])
    fields = next(reader)

    if len(fields) <= 3:
        print("Invalid: CSV line must have more than 3 fields.")
        return

    third_field = fields[2].strip()
    if is_valid_email(third_field):
        print("Valid email in 3rd field:", third_field)
    else:
        print("Invalid email in 3rd field:", third_field)



if __name__ == "__main__":
    line = input("Enter a CSV line: ")
    check_csv_line(line)
