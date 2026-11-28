class Employees:
    def __init__(self):
        self.employees = {
            # 1st floor
            101: {"name": "Worker1", "profession": "Table wiper", "department": "1st floor", "salary": 6750000},
            102: {"name": "Worker2", "profession": "Runner", "department": "1st floor", "salary": 5400000},
            103: {"name": "Worker3", "profession": "Waiter", "department": "1st floor", "salary": 5400000},
            104: {"name": "Worker4", "profession": "Barman", "department": "1st floor", "salary": 5400000},
            105: {"name": "Worker5", "profession": "Host", "department": "1st floor", "salary": 11000000},
            106: {"name": "Worker6", "profession": "Cashier", "department": "1st floor", "salary": 9450000},
            107: {"name": "Worker7", "profession": "Cashier", "department": "1st floor", "salary": 9450000},
            # 2nd floor
            108: {"name": "Worker8", "profession": "Table wiper", "department": "2nd floor", "salary": 5400000},
            109: {"name": "Worker9", "profession": "Waiter", "department": "2nd floor", "salary": 5400000},
            110: {"name": "Worker10", "profession": "Waiter", "department": "2nd floor", "salary": 5400000},
            111: {"name": "Worker11", "profession": "Barman", "department": "2nd floor", "salary": 5400000},
            112: {"name": "Worker12", "profession": "Runner", "department": "2nd floor", "salary": 5400000},
            # 3rd floor
            113: {"name": "Worker13", "profession": "Waiter", "department": "3rd floor", "salary": 5400000},
            114: {"name": "Worker14", "profession": "Waiter", "department": "3rd floor", "salary": 5400000},
            115: {"name": "Worker15", "profession": "Runner", "department": "3rd floor", "salary": 5400000},
            116: {"name": "Worker16", "profession": "Table wiper", "department": "3rd floor", "salary": 5400000},
            # Media and management
            117: {"name": "Worker17", "profession": "Media", "department": "Media", "salary": 3000000},
            118: {"name": "Worker18", "profession": "Media", "department": "Media", "salary": 3000000},
            119: {"name": "Worker19", "profession": "Manager", "department": "Management", "salary": 17000000},
            120: {"name": "Worker20", "profession": "Manager", "department": "Management", "salary": 17000000},
            # Basement
            121: {"name": "Worker21", "profession": "Chef", "department": "Basement", "salary": 36000000},
            122: {"name": "Worker22", "profession": "Cook", "department": "Basement", "salary": 7000000},
            123: {"name": "Worker23", "profession": "Cook", "department": "Basement", "salary": 7000000},
            124: {"name": "Worker24", "profession": "Cook", "department": "Basement", "salary": 7000000},
            125: {"name": "Worker25", "profession": "Cook", "department": "Basement", "salary": 7000000},
            126: {"name": "Worker26", "profession": "Cook", "department": "Basement", "salary": 7000000},
            127: {"name": "Worker27", "profession": "Cook", "department": "Basement", "salary": 7000000},
            128: {"name": "Worker28", "profession": "Cook", "department": "Basement", "salary": 7000000},
            129: {"name": "Worker29", "profession": "Cook", "department": "Basement", "salary": 7000000},
            130: {"name": "Worker30", "profession": "Cook", "department": "Basement", "salary": 7000000},
            131: {"name": "Worker31", "profession": "Cook", "department": "Basement", "salary": 7000000},
            132: {"name": "Worker32", "profession": "Cook", "department": "Basement", "salary": 7000000},
            133: {"name": "Worker33", "profession": "Cook", "department": "Basement", "salary": 7000000},
            134: {"name": "Worker34", "profession": "Dishwasher", "department": "Basement", "salary": 6750000},
            135: {"name": "Worker35", "profession": "Dishwasher", "department": "Basement", "salary": 6750000},
            136: {"name": "Worker36", "profession": "Dishwasher", "department": "Basement", "salary": 6750000},
            137: {"name": "Worker37", "profession": "Dish wiper", "department": "Basement", "salary": 5400000},
            138: {"name": "Worker38", "profession": "Dish wiper", "department": "Basement", "salary": 5400000},
        }
        self.next_id = 139

    def show(self):
        print("==== EMPLOYEES AND SALARIES ====")
        print("-" * 100)
        if not self.employees:
            print("No employees yet.")
            print("-" * 100)
        for emp_id, data in self.employees.items():
            print(f"ID: {emp_id} | Name: {data['name']} | Profession: {data['profession']} | Department: {data['department']} | Salary: {data['salary']:,}")
            print("-" * 100)

    def ask_text(self, text):
        value = input(text).strip()
        while value == "":
            print("This cannot be empty.")
            value = input(text).strip()
        return value

    def ask_number(self, text):
        value = input(text).strip()
        while not (value.isdecimal() and int(value) > 0):
            print("Please enter a number greater than 0.")
            value = input(text).strip()
        return int(value)

    def ask_id(self):
        value = input("Enter employee ID (0 to cancel): ").strip()
        if value.isdecimal() and int(value) in self.employees:
            return int(value)
        if value != "0":
            print("There is no employee with this ID.")
        return None

    def hire(self):
        name = self.ask_text("Enter the new employee's full name: ")
        profession = self.ask_text("Enter the new employee's profession: ")
        department = self.ask_text("Enter the new employee's department: ")
        salary = self.ask_number("Enter the new employee's salary: ")
        self.employees[self.next_id] = {"name": name, "profession": profession, "department": department, "salary": salary}
        print(f"New employee {name} has been hired. ID: {self.next_id}")
        self.next_id += 1

    def edit(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        data = self.employees[emp_id]
        print("Press Enter to keep the old value.")
        name = input(f"Name [{data['name']}]: ").strip()
        profession = input(f"Profession [{data['profession']}]: ").strip()
        department = input(f"Department [{data['department']}]: ").strip()
        salary = input(f"Salary [{data['salary']:,}]: ").strip()
        if name != "":
            data["name"] = name
        if profession != "":
            data["profession"] = profession
        if department != "":
            data["department"] = department
        if salary.isdecimal() and int(salary) > 0:
            data["salary"] = int(salary)
        elif salary != "":
            print("Salary was not changed: it must be a number greater than 0.")
        print(f"Employee {emp_id} has been updated.")

    def fire(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        name = self.employees[emp_id]["name"]
        while True:
            answer = input(f"Fire {name}? (yes/no): ").strip().lower()
            if answer == "yes":
                del self.employees[emp_id]
                print(f"{name} has been fired.")
                return
            if answer == "no":
                print("Cancelled.")
                return
            print("Please enter only yes or no.")

    def run(self):
        while True:
            self.show()
            print("1. Hire employee")
            print("2. Edit employee")
            print("3. Fire employee")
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
                print("There are only 4 options!")

if __name__ == "__main__":
    Employees().run()
