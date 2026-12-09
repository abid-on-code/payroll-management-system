import matplotlib.pyplot as plt


# Base Employee class
class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    # Abstract method for calculating gross salary
    def calculate_gross_salary(self):
        raise NotImplementedError

    # Calculate tax based on salary slabs
    def calculate_tax(self, gross_salary):
        if gross_salary <= 50000:
            return gross_salary * 0.10
        elif gross_salary <= 100000:
            return gross_salary * 0.20
        else:
            return gross_salary * 0.30

    # Calculate salary after deducting tax
    def calculate_net_salary(self):
        gross = self.calculate_gross_salary()
        tax = self.calculate_tax(gross)
        return gross - tax


# Salaried employee class (Inheritance)
class SalariedEmployee(Employee):
    def __init__(self, name, department, monthly_salary):
        super().__init__(name, department)
        self.monthly_salary = monthly_salary

    # Override gross salary calculation
    def calculate_gross_salary(self):
        return self.monthly_salary


# Hourly employee class (Inheritance)
class HourlyEmployee(Employee):
    def __init__(self, name, department, hourly_rate, hours_worked):
        super().__init__(name, department)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    # Calculate salary based on hourly rate
    def calculate_gross_salary(self):
        return self.hourly_rate * self.hours_worked


# Create employee objects
employees = [
    SalariedEmployee("Alice", "IT", 90000),
    SalariedEmployee("Bob", "HR", 45000),
    HourlyEmployee("Charlie", "IT", 500, 160),
    HourlyEmployee("David", "Finance", 600, 170),
    SalariedEmployee("Eva", "Finance", 120000),
]


# Store total net salary by department
department_payout = {}

for emp in employees:
    net_salary = emp.calculate_net_salary()

    # Add employee salary to their department total
    department_payout[emp.department] = department_payout.get(emp.department, 0) + net_salary


# Extract department names and payout values
departments = list(department_payout.keys())
payouts = list(department_payout.values())


# Create department-wise payroll bar chart
plt.bar(departments, payouts, color="maroon")

# Add chart labels and title
plt.xlabel("Department")
plt.ylabel("Total Monthly Payout")
plt.title("Department-wise Payroll Distribution")

# Adjust layout and display chart
plt.tight_layout()
plt.show()