class Employee:

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
        self.overtime_hours = []

    def add_overtime(self, hours):
        if hours > 0:
            self.overtime_hours.append(hours)
        else:
            print("Overtime hours must be positive!")

    def calculate_total_pay(self):
        total_overtime = sum(self.overtime_hours)
        overtime_pay = total_overtime * 50000
        return self.salary + overtime_pay

    def __str__(self):
        return (f"Name: {self.name}, "
                f"ID: {self.employee_id}, "
                f"Total Pay: {self.calculate_total_pay()} Toman")

    def __gt__(self, other):
        return self.calculate_total_pay() > other.calculate_total_pay()


emp1 = Employee("Ali", 101, 10000000)
emp2 = Employee("Sara", 102, 12000000)

emp1.add_overtime(5)
emp1.add_overtime(3)
emp1.add_overtime(2)

emp2.add_overtime(4)
emp2.add_overtime(6)

print("Employee 1:")
print(emp1)

print("Employee 2:")
print(emp2)

if emp1 > emp2:
    print("Employee 1 has higher salary.")
elif emp2 > emp1:
    print("Employee 2 has higher salary.")
else:
    print("Both employees have equal salary.")