class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_salary(self):
        return self.salary

class Manager(Employee):
    def get_salary(self):
        return self.salary + 5000

class Developer(Employee):
    def get_salary(self):
        return self.salary + 3000

m = Manager("Rahul", 50000)
d = Developer("Aman", 40000)

print(m.name, m.get_salary())
print(d.name, d.get_salary())