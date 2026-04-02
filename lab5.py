class NegativeNumberError(Exception):
    pass

try:
    a = float(input("Enter number 1: "))
    b = float(input("Enter number 2: "))
    op = input("Operator (+,-,*,/): ")

    if a < 0 or b < 0:
        raise NegativeNumberError("Negative numbers not allowed")

    if op == '+':
        print(a+b)
    elif op == '-':
        print(a-b)
    elif op == '*':
        print(a*b)
    elif op == '/':
        print(a/b)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Invalid input")

except NegativeNumberError as e:
    print(e)

finally:
    print("Calculation complete")