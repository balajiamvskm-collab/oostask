class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


class Developer(Employee):
    def __init__(self, name, basic_salary):
        super().__init__(name, basic_salary)

    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 20 / 100


class Manager(Employee):
    def __init__(self, name, basic_salary):
        super().__init__(name, basic_salary)

    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 30 / 100


class Intern(Employee):
    def __init__(self, name, basic_salary):
        super().__init__(name, basic_salary)

    def calculate_salary(self):
        return self.basic_salary + 2000


developer = Developer("Arun", 6000)
manager = Manager("Priya", 8000)
intern = Intern("Karthik", 1000)

print(developer.name, "salary:", developer.calculate_salary())
print(manager.name, "salary:", manager.calculate_salary())
print(intern.name, "salary:", intern.calculate_salary())