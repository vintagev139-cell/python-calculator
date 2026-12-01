# build calculator using python conditional statements and arithmetic operations
## This calculator can perform addition, subtraction, multiplication, power, modulus, and division operations.
# using two numbers as input from the user.

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
opp=operation = input("Enter operation (+, -, *, /, %, **): ")

if operation == '+':
    result = a + b
    print(f"The result of {a} + {b} is: {result}")
elif operation == '-':
    result = a - b
    print(f"The result of {a} - {b} is: {result}")
elif operation == '*':
    result = a * b
    print(f"The result of {a} * {b} is: {result}")
elif operation == '/':
    result = a / b
    print(f"The result of {a} / {b} is: {result}")
elif operation == '%':
    result = a % b
    print(f"The result of {a} % {b} is: {result}")
elif operation == '**':
    result = a ** b
    print(f"The result of {a} ** {b} is: {result}")
else:
    print("Invalid operation. please enter a valid operation (+, -, *, /, %, **)")
    