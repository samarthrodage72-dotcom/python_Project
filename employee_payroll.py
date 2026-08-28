import csv
import os
from datetime import datetime


class Employee:
    def __init__(self, emp_id, name, department, basic_salary, overtime_hours=0, bonus=0):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.basic_salary = float(basic_salary)
        self.overtime_hours = float(overtime_hours)
        self.bonus = float(bonus)

  
    def calculate_overtime(self):
        overtime_rate = 200
        return self.overtime_hours * overtime_rate

   
    def calculate_allowances(self):
        hra = self.basic_salary * 0.20
        da = self.basic_salary * 0.10
        return hra, da

    
    def calculate_gross_salary(self):
        hra, da = self.calculate_allowances()
        overtime = self.calculate_overtime()

        gross_salary = (
            self.basic_salary
            + hra
            + da
            + overtime
            + self.bonus
        )

        return gross_salary

    def calculate_deduction(self):
        return self.basic_salary * 0.05

    # Calculate net salary
    def calculate_net_salary(self):
        gross_salary = self.calculate_gross_salary()
        deduction = self.calculate_deduction()

        net_salary = gross_salary - deduction

        return net_salary

    def display(self):
        hra, da = self.calculate_allowances()
        overtime = self.calculate_overtime()
        gross = self.calculate_gross_salary()
        deduction = self.calculate_deduction()
        net = self.calculate_net_salary()

        print("\n======================================")
        print("        EMPLOYEE PAYSLIP")
        print("======================================")
        print(f"Employee ID      : {self.emp_id}")
        print(f"Employee Name    : {self.name}")
        print(f"Department       : {self.department}")
        print("--------------------------------------")
        print(f"Basic Salary     : ₹{self.basic_salary:.2f}")
        print(f"HRA              : ₹{hra:.2f}")
        print(f"DA               : ₹{da:.2f}")
        print(f"Overtime         : ₹{overtime:.2f}")
        print(f"Bonus            : ₹{self.bonus:.2f}")
        print("--------------------------------------")
        print(f"Gross Salary     : ₹{gross:.2f}")
        print(f"Deduction        : ₹{deduction:.2f}")
        print("--------------------------------------")
        print(f"NET SALARY       : ₹{net:.2f}")
        print("======================================")
        print(f"Generated On     : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        print("======================================\n")


class PayrollManagementSystem:

    def __init__(self):
        self.employees = {}
        self.filename = "employees.csv"

        self.load_employees()

    def add_employee(self):
        print("\n========== ADD EMPLOYEE ==========")

        emp_id = input("Enter Employee ID: ")

        if emp_id in self.employees:
            print("Employee ID already exists!")
            return

        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")

        try:
            basic_salary = float(input("Enter Basic Salary: "))
            overtime_hours = float(input("Enter Overtime Hours: "))
            bonus = float(input("Enter Bonus: "))
        except ValueError:
            print("Please enter valid numeric values.")
            return

        employee = Employee(
            emp_id,
            name,
            department,
            basic_salary,
            overtime_hours,
            bonus
        )

        self.employees[emp_id] = employee

        self.save_employees()

        print("Employee added successfully!")


    def display_employees(self):

        if not self.employees:
            print("\nNo employee records found.")
            return

        print("\n========== EMPLOYEE LIST ==========")

        for employee in self.employees.values():

            print("----------------------------------")
            print(f"ID         : {employee.emp_id}")
            print(f"Name       : {employee.name}")
            print(f"Department : {employee.department}")
            print(f"Basic Salary: ₹{employee.basic_salary:.2f}")


    def search_employee(self):

        emp_id = input("\nEnter Employee ID: ")

        if emp_id in self.employees:
            self.employees[emp_id].display()
        else:
            print("Employee not found.")



    def update_employee(self):

        emp_id = input("\nEnter Employee ID to update: ")

        if emp_id not in self.employees:
            print("Employee not found.")
            return

        employee = self.employees[emp_id]

        print("\nEnter new details")

        name = input(f"Name [{employee.name}]: ")
        department = input(f"Department [{employee.department}]: ")

        try:
            basic_salary = input(
                f"Basic Salary [{employee.basic_salary}]: "
            )

            overtime_hours = input(
                f"Overtime Hours [{employee.overtime_hours}]: "
            )

            bonus = input(
                f"Bonus [{employee.bonus}]: "
            )

            if name:
                employee.name = name

            if department:
                employee.department = department

            if basic_salary:
                employee.basic_salary = float(basic_salary)

            if overtime_hours:
                employee.overtime_hours = float(overtime_hours)

            if bonus:
                employee.bonus = float(bonus)

            self.save_employees()

            print("Employee updated successfully!")

        except ValueError:
            print("Invalid input.")


    def delete_employee(self):

        emp_id = input("\nEnter Employee ID to delete: ")

        if emp_id in self.employees:

            del self.employees[emp_id]

            self.save_employees()

            print("Employee deleted successfully!")

        else:
            print("Employee not found.")



    def generate_payslip(self):

        emp_id = input("\nEnter Employee ID: ")

        if emp_id in self.employees:

            employee = self.employees[emp_id]

            employee.display()

        else:
            print("Employee not found.")

    def save_employees(self):

        with open(
            self.filename,
            "w",
            newline=""
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Employee ID",
                "Name",
                "Department",
                "Basic Salary",
                "Overtime Hours",
                "Bonus"
            ])

            for employee in self.employees.values():

                writer.writerow([
                    employee.emp_id,
                    employee.name,
                    employee.department,
                    employee.basic_salary,
                    employee.overtime_hours,
                    employee.bonus
                ])



    def load_employees(self):

        if not os.path.exists(self.filename):
            return

        try:

            with open(
                self.filename,
                "r"
            ) as file:

                reader = csv.DictReader(file)

                for row in reader:

                    employee = Employee(
                        row["Employee ID"],
                        row["Name"],
                        row["Department"],
                        row["Basic Salary"],
                        row["Overtime Hours"],
                        row["Bonus"]
                    )

                    self.employees[employee.emp_id] = employee

        except Exception as e:

            print("Error loading employee data:", e)


    def menu(self):

        while True:

            print("\n")
            print("==========================================")
            print("    EMPLOYEE PAYROLL MANAGEMENT SYSTEM")
            print("==========================================")
            print("1. Add Employee")
            print("2. Display Employees")
            print("3. Search Employee")
            print("4. Update Employee")
            print("5. Delete Employee")
            print("6. Generate Payslip")
            print("7. Exit")
            print("==========================================")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_employee()

            elif choice == "2":
                self.display_employees()

            elif choice == "3":
                self.search_employee()

            elif choice == "4":
                self.update_employee()

            elif choice == "5":
                self.delete_employee()

            elif choice == "6":
                self.generate_payslip()

            elif choice == "7":
                print("\nThank you for using Payroll Management System!")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":

    payroll_system = PayrollManagementSystem()

    payroll_system.menu()