class Employee:
    def __init__(self, first_name, last_name, job_level, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.job_level = job_level
        self.salary = salary

    def short_term_bonus(self):
        rates = {1: 0.25, 2: 0.20, 3: 0.10}
        return self.salary * rates.get(self.job_level, 0.0)

    def display_info(self):
        print(f"Employee: {self.first_name} {self.last_name}")
        print(f"Job Level: {self.job_level}")
        print(f"Salary: ${self.salary:,.2f}")
        print(f"Short-Term Bonus: ${self.short_term_bonus():,.2f}")
        print("-" * 35)


class Manager(Employee):
    def __init__(self, first_name, last_name, job_level, salary):
        super().__init__(first_name, last_name, job_level, salary)

    def long_term_bonus(self):
        return self.salary * 0.40

    def display_info(self):
        print(f"Manager: {self.first_name} {self.last_name}")
        print(f"Job Level: {self.job_level}")
        print(f"Salary: ${self.salary:,.2f}")
        print(f"Short-Term Bonus: ${self.short_term_bonus():,.2f}")
        print(f"Long-Term Bonus (40%): ${self.long_term_bonus():,.2f}")
        print("-" * 35)


def main():
    emp1 = Employee("Alice", "Johnson", 2, 65000.00)
    emp2 = Employee("Bob", "Smith", 3, 52000.00)

    mgr1 = Manager("Carol", "Williams", 1, 110000.00)
    mgr2 = Manager("David", "Brown", 1, 125000.00)

    emp1.display_info()
    emp2.display_info()
    mgr1.display_info()
    mgr2.display_info()

    input("Press Enter to exit...")


if __name__ == "__main__":
    main()
