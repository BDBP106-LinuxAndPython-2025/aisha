def calculate(n1, n2, operation):
    try:
        if operation == "add":
            result = n1 + n2
        elif operation == "subtract":
            result = n1 - n2
        elif operation == "multiplication":
            result = n1 * n2
        elif operation == "division":
            result = n1 / n2
        else:
            raise ValueError(f"Invalid operation '{operation}'. Supported: add, subtract, multiplication, division.")

        print(f"Result of {operation} between {n1} and {n2} is: {result}")

    except ValueError as ve:
        print("ValueError:", ve)
    except ZeroDivisionError:
        print("ZeroDivisionError: Cannot divide by zero.")
    finally:
        print("Operation completed.\n")




calculate(10, 5, "addition")
calculate(10, 0, "division")
calculate(10, 5, "multiply")
calculate(7, 3, "multiplication")
calculate(15, 5, "subtract")
