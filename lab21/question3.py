
class AgeTooYoungError(Exception):
    pass

def checkAge(age):
    if age < 18:

        raise AgeTooYoungError("Age must be more than 18")
    else:
        print("Age is valid.")

try:
    checkAge(3)
except AgeTooYoungError as e:
    print("Error:", e)
