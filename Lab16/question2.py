def power(base, n):
    result = 1
    for i in range(n):
        result *=base

    return result

print(power(2,5))