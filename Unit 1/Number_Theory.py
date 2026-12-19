
# Name: Divya Prakash
# Roll No: _Ru-25-10479_________
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Number Pyramid")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice!")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a number: "))

        if n > 1:
            prime = True
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

            print("Prime Number" if prime else "Not Prime")

        else:
            print("Not Prime")

        print("Prime factors:")
        num = n
        for i in range(2, abs(num) + 1):
            while num != 0 and num % i == 0:
                print(i, end=" ")
                num //= i
        print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        s = str(n)

        total = sum(int(d) ** len(s) for d in s)
        print("Armstrong Number" if total == n else "Not Armstrong")

        print("Palindrome" if s == s[::-1] else "Not Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD:", gcd)
        print("LCM:", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        print("Program exited.")
        break

    else:
        pass
        print("Invalid option!")
