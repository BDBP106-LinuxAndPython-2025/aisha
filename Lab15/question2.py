#!/user/bin/python

principal =(float(input("Enter the principal amount: ")))
rate=(float(input("Enter the rate of interest: ")))
time=(float(input("Enter the time: ")))

simple_interest=(principal * rate * time ) / 100
print(simple_interest)

amount=principal + simple_interest
print(amount)