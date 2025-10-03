from os import MFD_ALLOW_SEALING


def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
        else:
            return True
def nextPrime(n):
    nu=n+1
    while not is_prime(nu):
        nu+=1
    return nu

n=int(input("enter the number"))
print(nextPrime(n))
