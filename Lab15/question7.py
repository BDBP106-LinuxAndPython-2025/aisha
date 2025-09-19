number = int(input("Enter the number: "))

original_num = number
reverse = 0
while number > 0:
    digit = number % 10
    reverse = (reverse * 10) + digit
    number = number // 10

if original_num == reverse:
        print("The number is palindrome")
else:
        print("The number is not palindrome")
