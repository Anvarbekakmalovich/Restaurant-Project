class Employees:
    def __init__(self):
        self.employees = {
            
        }
        self.next_id = 101

    def show(self):
        print("==== EMPLOYEES AND SALARIES ====")
        print("-" * 40)
        if not self.employees:
            print("No employees yet.")
            print("-" * 40)
        for emp_id, data in self.employees.items():
            print(f"ID: {emp_id} | Name: {data['name']} | Department: {data['department']} | Salary: {data['salary']:,}")
            print("-" * 40)

    def ask_text(self, text):
        value = input(text).strip()
        while value == "":
            print("This cannot be empty.")
            value = input(text).strip()
        return value

    def ask_number(self, text):
        value = input(text).strip()
        while not (value.isdigit() and int(value) > 0):
            print("Please enter a number greater than 0.")
            value = input(text).strip()
        return int(value)

    def ask_id(self):
        value = input("Enter employee ID (0 to cancel): ").strip()
        if value.isdigit() and int(value) in self.employees:
            return int(value)
        if value != "0":
            print("There is no employee with this ID.")
        return None

    def hire(self):
        name = self.ask_text("Enter new employee's full name: ")
        department = self.ask_text("Enter new employee's department: ")
        salary = self.ask_number("Enter new employee's salary: ")
        self.employees[self.next_id] = {"name": name, "department": department, "salary": salary}
        print(f"New employee {name} is hired. ID: {self.next_id}")
        self.next_id += 1

    def edit(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        data = self.employees[emp_id]
        print("Press Enter to keep the old value.")
        name = input(f"Name [{data['name']}]: ").strip()
        department = input(f"Department [{data['department']}]: ").strip()
        salary = input(f"Salary [{data['salary']:,}]: ").strip()
        if name != "":
            data["name"] = name
        if department != "":
            data["department"] = department
        if salary.isdigit() and int(salary) > 0:
            data["salary"] = int(salary)
        elif salary != "":
            print("Salary was not changed: it must be a number greater than 0.")
        print(f"Employee {emp_id} is updated.")

    def fire(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        name = self.employees[emp_id]["name"]
        answer = input(f"Fire {name}? (yes/no): ").strip().lower()
        if answer == "yes":
            del self.employees[emp_id]
            print(f"{name} is fired.")
        else:
            print("Cancelled.")

    def run(self):
        while True:
            self.show()
            print("1. Hire Employee")
            print("2. Edit Employee")
            print("3. Fire Employee")
            print("0. Back")
            choice = input("Enter command (0-3): ").strip()
            if choice == "1":
                self.hire()
            elif choice == "2":
                self.edit()
            elif choice == "3":
                self.fire()
            elif choice == "0":
                break
            else:
                print("There are 4 options only!")
Employees().run()