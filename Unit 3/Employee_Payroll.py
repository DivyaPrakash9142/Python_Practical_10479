
# Name: Divya Prakash
# Roll No: _RU-25-10479_________
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("\nEmployee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)
        print("Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


employees = []

n = int(input("Enter number of employees: "))

for i in range(n):
    print("\n1. Full Time")
    print("2. Part Time")
    print("3. Intern")

    choice = int(input("Enter employee type: "))

    emp_id = input("Enter employee ID: ")
    name = input("Enter name: ")
    department = input("Enter department: ")

    if choice == 1:
        salary = float(input("Base salary: "))
        hra = float(input("HRA: "))
        da = float(input("DA: "))
        bonus = float(input("Bonus: "))

        obj = FullTimeEmployee(
            emp_id, name, department, salary, hra, da, bonus
        )

    elif choice == 2:
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))

        obj = PartTimeEmployee(
            emp_id, name, department, rate, hours
        )

    elif choice == 3:
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance percentage: "))

        obj = Intern(
            emp_id, name, department, stipend, attendance
        )

    else:
        print("Invalid employee type!")
        continue

    employees.append(obj)

print("\n===== MONTHLY PAYROLL REPORT =====")

total = 0

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("\nTotal Monthly Expenditure:", total)
