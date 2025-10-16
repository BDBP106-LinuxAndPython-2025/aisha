import math_utils
import string_utils


# Part (a)
a, b = 34, 45
print("Addition:", math_utils.add(a, b))
print("Subtraction:", math_utils.subtract(a, b))
print("Multiplication:", math_utils.multiply(a, b))
print("Division:", math_utils.divide(a, b))
print("Remainder:", math_utils.remainder(a, b))

#part(b)
str1, str2 = "BDBH", "101"
print("To Lowercase:", string_utils.to_lowercase(str1))
print("To Uppercase:", string_utils.to_uppercase(str2))
print("Concatenation:", string_utils.concatenate(str1, str2))


