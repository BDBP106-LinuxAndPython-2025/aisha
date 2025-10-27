import math
print(math.sqrt(16))  # Output: 4.0

#  Import a specific function or variable
from math import sqrt
print(sqrt(25))  # Output: 5.0

#  Import with an alias
import math as m
print(m.factorial(5))  # Output: 120

#  Import all contents (not recommended for large modules)
from math import *
print(sin(0))  # Output: 0.0