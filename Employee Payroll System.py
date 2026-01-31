# Employee Payroll System using Python OOP

class Employee:
    company_name = "Tech Solutions"   # class variable

    def __init__(self, emp_id, name):
        self.emp_id = emp_id
        self.name = name

    def calculate_salary(self):
        return 0

    def display(self):
        print(f"ID: {self.emp_id}, Name: {self.name}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, monthly_salary):
        super().__init__(emp_id, name)
        self.monthly_salary = monthly_salary

    def calculate_salary(self):   # method overriding
        return self.monthly_salary

    def display(self):
        print(
            f"ID: {self.emp_id}, Name: {self.name}, "
            f"Type: Full-Time, Salary: {self.calculate_salary()}"
        )


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, hours_worked, rate_per_hour):
        super().__init__(emp_id, name)
        self.hours_worked = hours_worked
        self.rate_per_hour = rate_per_hour

    def calculate_salary(self):   # method overriding
        return self.hours_worked * self.rate_per_hour

    def display(self):
        print(
            f"ID: {self.emp_id}, Name: {self.name}, "
            f"Type: Part-Time, Salary: {self.calculate_salary()}"
        )


class PayrollSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, emp):
        self.employees.append(emp)
        print("Employee added successfully")

    def show_payroll(self):
        if not self.employees:
            print("No employees found")
            return
        print("\n--- Payroll Details ---")
        for emp in self.employees:
            emp.display()   # polymorphism


# Menu-driven program
payroll = PayrollSystem()

while True:
    print("\n--- Employee Payroll Menu ---")
    print("1. Add Full-Time Employee")
    print("2. Add Part-Time Employee")
    print("3. Show Payroll")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        salary = float(input("Enter Monthly Salary: "))
        emp = FullTimeEmployee(emp_id, name, salary)
        payroll.add_employee(emp)

    elif choice == 2:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        hours = int(input("Enter Hours Worked: "))
        rate = float(input("Enter Rate per Hour: "))
        emp = PartTimeEmployee(emp_id, name, hours, rate)
        payroll.add_employee(emp)

    elif choice == 3:
        payroll.show_payroll()

    elif choice == 4:
        print("Exiting Payroll System")
        break

    else:
        print("Invalid choice")
