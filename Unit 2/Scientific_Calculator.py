
# Name: Divya Prakash
# Roll No: RU-25-10479__________
# Unit: 2
# Question: 2.3

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n===== SCIENTIFIC CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Show History")
    print("10. Exit")

    try:
        ch = int(input("Enter choice: "))

        if ch == 10:
            print("Calculator closed.")
            break

        if ch == 9:
            print("History:", history)
            continue

        if ch < 1 or ch > 10:
            raise ValueError("Invalid menu choice")

        if ch in [6, 8]:
            a = float(input("Enter number: "))
        else:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

        if ch == 1:
            result = a + b
        elif ch == 2:
            result = a - b
        elif ch == 3:
            result = a * b
        elif ch == 4:
            result = a / b
        elif ch == 5:
            result = a ** b
        elif ch == 6:
            if a < 0:
                raise NegativeSqrtError("Negative square root not allowed")
            result = math.sqrt(a)
        elif ch == 7:
            if a <= 0:
                raise ValueError("Log requires positive number")
            result = math.log(a)
        elif ch == 8:
            result = math.sin(math.radians(a))

        print("Result:", result)
        history.append((ch, result))

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except NegativeSqrtError as e:
        print("Error:", e)

    except ValueError as e:
        print("Invalid input:", e)

    except OverflowError:
        print("Number is too large.")

    else:
        print("Calculation completed successfully.")

    finally:
        print("Calculator audit: Operation checked.")
