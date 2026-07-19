import math

while True:
    first = input("Enter first number (or type 'end' to exit): ")

    if first.lower() == "end":
        print("Calculator shutting down...")
        break

    num1 = float(first)

    operation = input("Enter operation (+, -, *, /, sin, cos, tan, log, sqrt, pi): ").lower()

    if operation in ["+", "-", "*", "/"]:
        num2 = float(input("Enter second number: "))

        if operation == "+":
            print("Result:", num1 + num2)

        elif operation == "-":
            print("Result:", num1 - num2)

        elif operation == "*":
            print("Result:", num1 * num2)

        elif operation == "/":
            if num2 == 0:
                print("Error: Division by zero is not allowed.")
            else:
                print("Result:", num1 / num2)

    elif operation in ["sin", "cos", "tan"]:
        unit = input("Is the number in Degrees or Radians? (d/r): ").lower()

        if unit == "d":
            num1 = math.radians(num1)

        if operation == "sin":
            print("Result:", math.sin(num1))

        elif operation == "cos":
            print("Result:", math.cos(num1))

        elif operation == "tan":
            print("Result:", math.tan(num1))

    elif operation == "log":
        if num1 <= 0:
            print("Error: Logarithm is only defined for positive numbers.")
        else:
            print("Result:", math.log(num1))

    elif operation == "sqrt":
        if num1 < 0:
            print("Error: Square root is only defined for non-negative numbers.")
        else:
            print("Result:", math.sqrt(num1))

    elif operation == "pi":
        print("Result:", math.pi)

    else:
        print("Invalid operation.")