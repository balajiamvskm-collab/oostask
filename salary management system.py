class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary
    def calculate_salary(self):
        return self.basic_salary
class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary * 1.20 
class Manager(Employee):
    def calculate_salary(self):
        return self.basic_salary * 1.30 
class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000 
employees = [Developer("Asha", 50000),Manager("Ravi", 70000),Intern("Mina", 15000)]
for employee in employees:
    print(f"{employee.name}: ₹{employee.calculate_salary():,.2f}")
