import math

N=(int(input("Enter a number: ")))
if N<= 1:
    exit()

else:
    i: int
for i in range(2, int(math.sqrt(N))+1):
    if N % i== 0:
       print("Number is not prime.")
       break
else:
    print("Number is prime.")



