
# Name: Divya Prakash
# Roll No: _RU-25-10479_________
# Unit: 2
# Question: 2.2

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def list_sum(lst):
    if not lst:
        return 0
    return lst[0] + list_sum(lst[1:])

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)

def student(name, course):
    print("Name:", name)
    print("Course:", course)

while True:
    print("\n1. Factorial")
    print("2. Fibonacci")
    print("3. Recursive List Sum")
    print("4. Data Pipeline")
    print("5. Default and Keyword Arguments")
    print("6. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif ch == 2:
        n = int(input("Enter position: "))
        print("Fibonacci:", fibonacci(n))

    elif ch == 3:
        nums = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(nums))

    elif ch == 4:
        nums = list(map(int, input("Enter numbers: ").split()))

        clean = list(filter(lambda x: x >= 0, nums))
        even = list(filter(lambda x: x % 2 == 0, clean))
        squared = list(map(lambda x: x ** 2, even))
        discounted = list(map(lambda x: x * 0.9, squared))

        print("Original:", nums)
        print("Clean:", clean)
        print("Even:", even)
        print("Squared:", squared)
        print("After 10% discount:", discounted)

    elif ch == 5:
        greet()
        greet("Divya")
        student(course="Python", name="Divya")
        print("Operations:", operations)

    elif ch == 6:
        break

    else:
        print("Invalid choice!")
