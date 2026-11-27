#Main Menu
def Main_menu():
    print()
    print("==== Welcome to Khanate Restaurant! ====")
    print("1. Employees and salaries")
    print("2. Meals")
    print("3. Customer reviews")
    print("4. Weaknesses")
    print("5. Monitoring (Finances)")
    print("6. Debts")
    print("0. Exit")
    print()




#1. Employees and Salaries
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
        profession = self.ask_text("Enter new employee's profession: ")
        department = self.ask_text("Enter new employee's department: ")
        salary = self.ask_number("Enter new employee's salary: ")
        self.employees[self.next_id] = {"name": name, "profession": profession, "department": department, "salary": salary}
        print(f"New employee {name} is hired. ID: {self.next_id}")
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



#2. Meals program





#3. Customer Reviews program
class ReviewList:
    def __init__(self):
        self.reviews = [
            {
                "author": "Саодат М",
                "rating": 5,
                "date": "19 июля 2025",
                "comment": (
                    "Мне очень понравились блюда Хорезмской кухни , обслуживание на"
                    " высшем уровне, блюда свежего приготовления, мясные блюда"
                    " приготовлены мягко , без какого либо изъяна👏"
                ),
                "response": "",
            },
            {
                "author": "Эля",
                "rating": 5,
                "date": "4 декабря 2025",
                "comment": (
                    "сервис 5/5 - быстрая подача\n"
                    "еда 4/5 - плов отличный, но тухум борак не сильно зашел\n"
                    "атмосфера 5/5 - спокойно, фоновая легкая музыка"
                ),
                "response": "",
            },
            {
                "author": "",
                "rating": 5,
                "date": "5 дней назад",
                "comment": (
                    "Часто бываю очень хороший плов в Ташкенте именно национальная"
                    " хорезмская кухня"
                ),
                "response": "",
            },
            {
                "author": "Тургун Миноваров",
                "rating": 4,
                "date": "9 января",
                "comment": (
                    "Был несколько раз, всё время разное качество приготовления,"
                    " обслуживание немного долгое, цены не дешёвые"
                ),
                "response": "",
            },
            {
                "author": "Евгения К.",
                "rating": 1,
                "date": "22 марта 2025",
                "comment": (
                    "Не могу оценить кухню, так как не удалось сделать заказ."
                    " Обслуживание на нуле. За столик посадить посадили, а обслужить не"
                    " удосужились. Просидели минут 20, никто так и не подошел."
                    " Развернулись и ушли"
                ),
                "response": "",
            },
            {
                "author": "Адиль",
                "rating": 5,
                "date": "16 декабря 2024",
                "comment": (
                    "Самая лучшая хорезмская кухня в городе, очень вкусно, прекрасное"
                    " обслуживание"
                ),
                "response": "",
            },
        ]

    def show_reviews(self):
        if not self.reviews:
            print("No reviews yet.")
            print()
            return

        print("="*50)
        print("         CUSTOMER REVIEW LIST (Khanate)")
        print("="*50)

        for i, item in enumerate(self.reviews, start=1):
            if item["author"] != "":
                print(f"{i}. {item['author']}")
            else:
                print(f"{i}.")

            print(f"    Rating: {item['rating']} | Date: {item['date']}")

            lines = item["comment"].split("\n")
            for line in lines:
                words = line.split(" ")
                current_line = ""
                for word in words:
                    if current_line == "":
                        current_line = word
                    elif len(current_line) + len(word) + 1 <= 46:
                        current_line = current_line + " " + word
                    else:
                        print("   ", current_line)
                        current_line = word
                if current_line != "":
                    print("   ", current_line)

            if item["response"] != "":
                print(f"    -> Response: {item['response']}")

            print("-"*50)
        print()

    def respond_menu(self):
        self.show_reviews()
        while True:
            try:
                review_number = int(input("Enter the review number to respond to (0 to exit): "))
            except ValueError:
                print("Please enter a valid number!")
                print()
                continue

            if 1 <= review_number <= len(self.reviews):
                reply_text = input("Enter your response: ")
                self.reviews[review_number - 1]["response"] = reply_text
                print("Response added successfully!")
                print()
                break
            elif review_number == 0:
                break
            else:
                print("Invalid review number!")
                print()

    def show_responses(self):
        has_response = False
        for item in self.reviews:
            if item["response"] != "":
                has_response = True
                break

        if not has_response:
            print("No responses yet.")
            print()
            return

        print("="*50)
        print("            RESPONSES (Khanate)")
        print("="*50)

        for i, item in enumerate(self.reviews, start=1):
            if item["response"] != "":
                if item["author"] != "":
                    print(f"{i}. {item['author']}")
                else:
                    print(f"{i}.")

                print(f"    Rating: {item['rating']} | Date: {item['date']}")
                print("    Response:")

                lines = item["response"].split("\n")
                for line in lines:
                    words = line.split(" ")
                    current_line = ""
                    for word in words:
                        if current_line == "":
                            current_line = word
                        elif len(current_line) + len(word) + 1 <= 46:
                            current_line = current_line + " " + word
                        else:
                            print("   ", current_line)
                            current_line = word
                    if current_line != "":
                        print("   ", current_line)

                print("-"*50)
        print()

    def choice(self):
        while True:
            print("1. Show Reviews")
            print("2. Respond to Review")
            print("3. Show Responses")
            print("0. Exit")
            try:
                c = int(input("Choose option 0-3: "))
            except ValueError:
                print("Please enter a number (0-3)")
                print()
                continue
            print()

            if c == 1:
                self.show_reviews()
            elif c == 2:
                self.respond_menu()
            elif c == 3:
                self.show_responses()
            elif c == 0:
                break
            else:
                print("Only 4 options (0-3)")
                print()




#4. Weaknesses
class Weaknesses:
    def __init__(self):
        self.problems = [
            "Several chairs are broken",
            "Old menu design",
            "Old design of a building",
            "lack of space for children playground in the ground floor",
            "Lack of waiters",
            "Lack of cleaners",
            "Poor ventilation in the kitchen",
            "Not enough parking spaces",
            "Weak Wi-Fi signal",
            "Noisy air conditioning"
        ]
        self.history = []  

    def ask_solution(self, problem):
        while True:
            solution = input(f'How was "{problem}" solved?: ').strip()
            if solution == "":
                print("Please enter a solution")
                continue
            return solution

    def show(self):
        if not self.problems:
            print("--! No Problems found !--")
            print()
        else:
            print("==== WEAKNESSES ====")
            for i, problem in enumerate(self.problems, start=1):
                print(f"{i}. {problem}")
            print("-" * 40)
            print()

    def show_history(self):
        if not self.history:
            print(" ==== HISTORY IS EMPTY ==== ")
            print()
            return
        print(" ==== HISTORY ==== ")
        for i, (problem, solution) in enumerate(self.history, start=1):
            print(f"{i}. Problem: {problem}")
            print(f"   Solution: {solution}")
        print("-" * 40)
        print()

    def solve_all(self):
        if not self.problems:
            print("--! No problems found !--")
            print()
            return
        while True:
            answer = input("Mark all problems as solved? (yes/no): ").strip().lower()
            if answer == "yes":
                for problem in self.problems:                 
                    solution = self.ask_solution(problem)     
                    self.history.append((problem, solution))  
                self.problems.clear()
                print("All problems are solved")
                print()
                break
            elif answer == "no":
                print("Problems are not deleted.")
                print()
                break
            else:
                print("Please enter only YES or NO")

    def solve_one(self):
        if not self.problems:
            print("--! No problems found !--")
            print()
            return
        while True:
            try:
                number = int(input("Which problem is solved? (0 to exit): "))
            except ValueError:
                print("Please enter only number")
                continue
            if number == 0:
                break
            elif 1 <= number <= len(self.problems):
                print()
                print(self.problems[number-1])
                while True:
                    sure = input("Is that problem solved? (yes/no): ").strip().lower() 
                    if sure == "yes":
                        problem = self.problems[number - 1]       
                        solution = self.ask_solution(problem)     
                        self.history.append((problem, solution))  
                        self.problems.pop(number - 1)
                        print("Problem is solved")
                        print()
                        break
                    elif sure == "no":
                        print("Problem is not solved.")
                        break
                    else:
                        print("Please enter yes or no.")
                if not self.problems:
                    print("--! All problems are solved !--")
                    print()
                    break
            else:
                print("Problem is not found")

    def add(self):
        while True:
            text = input("Enter new weakness: ").strip()
            if text == "":
                print("Please enter a weakness")
                print()
                continue
            self.problems.append(text)
            print("Weakness is added")
            print()
            break

    def run(self):
        while True:
            print()
            self.show()
            print()
            print("1 Mark all problems as solved")
            print("2 Mark a problem as solved")
            print("3 Add a weakness")
            print("4 Show history")              
            print("0 Back")
            print()
            choice = input("Choose: ").strip()

            if choice == "1":
                self.solve_all()
            elif choice == "2":
                self.solve_one()
            elif choice == "3":
                self.add()
            elif choice == "4":                  
                self.show_history()             
            elif choice == "0":
                return
            else:
                print("Please choose 0-4")       



#5. Monitoring
DAYS = {"day": 1, "week": 7, "month": 30, "year": 365}


class Monitoring:
    def __init__(self, year=2026, balance=0):
        self.balance = balance
        self.year = year
        self.income_list = []   
        self.outcome_list = []  

    def ask_number(self, text):
        while True:
            number = float(input(text))
            if number <= 0 or number == float("inf"):
                print("Amount must be a number greater than 0")
                continue
            return number

    def ask_year(self):
        while True:
            answer = input("Is this income for current year? (yes/no) ").lower().strip()
            if answer == "yes":
                return self.year
            elif answer == "no":
                year = int(input("Enter the year of this income: "))
                return year
                
            else:
                print("Please type yes or no")

    def income1(self, income, period, label):
        days = DAYS[period]
        self.income_list.append(
            {"amount": income, "period": period, "label": label, "days": days}
        )
        self.balance = self.balance + income
        print("Income was added to balance")
        print(f"Balance: {self.balance}")
        print()

    def range_day(self, income):
        print(f"Income for the day: {income:.2f}")

    def range_week(self, income):
        week_average = income / 7
        print(f"Daily average income for this week: {week_average:.2f}")

    def range_month(self, income, name):
        month_average = income / 30
        print(f"Daily average income for {name}: {month_average:.2f}")

    def range_year(self, income, year):
        year_average = income / 365
        print(f"Daily average income for {year}: {year_average:.2f}")

    def add_income_menu(self):
        inc = self.ask_number("Enter income: ")

        while True:
            long = input("Is it income of day/week/month/year? ").lower().strip()
            if long in ("day", "week", "month", "year"):
                break
            print("Please type day, week, month or year")

        label = ""
        if long == "month":
            while label == "":
                label = input("Which month? ").strip()
        elif long == "year":
            label = str(self.ask_year())

        self.income1(inc, long, label)

        if long == "day":
            self.range_day(inc)
        elif long == "week":
            self.range_week(inc)
        elif long == "month":
            self.range_month(inc, label)
        else:
            self.range_year(inc, label)
        print()

    def outcome1(self, outcome, comment):
        self.outcome_list.append({"amount": outcome, "comment": comment})
        self.balance = self.balance - outcome
        print("Outcome was taken from balance")
        print(f"Balance: {self.balance}")
        print()

    def add_outcome_menu(self):
        out = self.ask_number("Enter outcome: ")
        if out > self.balance:
            print(f"Insufficient funds! Balance: {self.balance}.")
            print()
            return
        comment = input("What was the money spent on? ").strip()
        if comment == "":
            comment = "No comment"
        self.outcome1(out, comment)

    def show_finance(self):
        total_income = sum(item["amount"] for item in self.income_list)
        total_outcome = sum(item["amount"] for item in self.outcome_list)
        total_days = sum(item["days"] for item in self.income_list)

        grand_income = total_income - total_outcome

        if total_days > 0:
            average = total_income / total_days
        else:
            average = 0

        print("==== MONITORING ====")
        print(f"Balance: {self.balance}")
        print(f"Total income: {total_income}")
        print(f"Total outcome: {total_outcome}")
        print(f"Grand income (excluding outcomes): {grand_income}")
        print(f"Average daily income (all entries): {average:.2f}")
        print()

        if self.income_list:
            print("Income history:")
            for item in self.income_list:
                text = item["period"]
                if item["label"] != "":
                    text = text + " " + item["label"]
                print(f"- {item['amount']}: {text}")
            print()

        if self.outcome_list:
            print("Spending history:")
            for item in self.outcome_list:
                print(f"- {item['amount']}: {item['comment']}")
            print()

    def choice(self):
        while True:
            print("1. Add Income")
            print("2. Add Outcome")
            print("3. Show Balance")
            print("0. Exit")
            try:
                c = int(input("Choose option 0-3: "))
            except ValueError:
                print("Please enter a number (0-3)")
                print()
                continue
            print()

            if c == 1:
                self.add_income_menu()
            elif c == 2:
                self.add_outcome_menu()
            elif c == 3:
                self.show_finance()
            elif c == 0:
                print("Goodbye!")
                break
            else:
                print("Only 4 options (0-3)")
                print()




#6. Debts
MONTHS = {
    "January": 31, "February": 29, "March": 31, "April": 30,
    "May": 31, "June": 30, "July": 31, "August": 31,
    "September": 30, "October": 31, "November": 30, "December": 31,
}
class Debts:
    def __init__(self, year=2026, today=18, month="November", total_debts=0):
        self.debts_list = []
        self.year = year
        self.today = today
        self.month = month
        self.total_debts = total_debts

    def ask_number(self, text):
        while True:
            try:
                number = float(input(text))
            except ValueError:
                print("Please enter a number")
                continue
            if number <= 0:
                print("Amount must be a number greater than 0")
                continue
            return number

    def ask_days(self, txt):
        while True:
            day = int(input(txt))
            if day <0:
                print("Please enter amount of days.")
                continue
            return day

    def ask_month(self):
        while True:
            month = input("Enter the month of the debt: ").strip().capitalize()
            if month in MONTHS:
                return month
            print("Please enter a valid month name, e.g. March")

    def ask_day(self, txt, max_day):
        while True:
            try:
                day = int(input(txt))
            except ValueError:
                print("Please enter a whole number.")
                continue
            if not 1 <= day <= max_day:
                print(f"Day must be between 1 and {max_day}.")
                continue
            return day
            

    def pay_debt(self):
        if not self.debts_list:
            print("No debts to pay.")
            return

        while True:
            try:
                all_paid = input("Are all debts paid? yes/no ").lower().strip()
            except ValueError:
                print("Please enter YES or NO")
                continue

            if all_paid == "yes":
                self.debts_list.clear()
                print("All debts are paid!")
                print()
                return
            elif all_paid == "no":
                break
            print()
        while True:
            number = int(self.ask_number("Which debt is paid? "))
            if not 1 <= number <= len(self.debts_list):
                print("No debt with that number.")
                continue
            print()
            break

        paid = self.debts_list[number - 1]
        print(f"Amount: {paid['amount']}")
        print(f"Debt was taken in {paid['date']} {paid['month']}")
        if paid["comment"]:
            print(f"Comment: {paid['comment']}")
        else:
            print("--! No comment !--")

        while True:
            full = input("Is this debt paid fully? (yes/no) ").lower().strip()
            print()
            if full == "yes":
                self.debts_list.pop(number - 1)
                print("Debt fully paid and removed.")
                print()
                return
            elif full == "no":
                while True:
                    paid_part = self.ask_number("Enter paid amount of debt: ")
                    if paid_part > paid["amount"]:
                        print("Paid amount is bigger than the debt.")
                        print()
                        continue
                    break
                paid_percent = 100/paid["amount"] * paid_part
                paid["amount"] -= paid_part
                if paid["amount"] == 0:
                    self.debts_list.pop(number - 1)
                    print("Debt fully paid and removed.")
                    print()
                else:
                    print()
                    print(f"Debt {paid_percent:.2f}% paid")
                    print(f"Remaining: {paid['amount']}")
                    print()
                return
            else:
                print("Only yes or no")
            print()
        

    def add_debt(self):
        amount = self.ask_number("Enter amount of new debt: ")
        comment = input("Enter the comment (press ENTER to skip): ")
        print()

        while True:
            when = input("Was debt got today? (yes/no) ").lower().strip()
            if when in ("yes", "no"):
                break
            print("Only yes or no")

        if when == "yes":
            day = self.today
            month = self.month
        else:
            month = self.ask_month()
            day = self.ask_day("Enter the day of the month: ", MONTHS[month])

        self.debts_list.append({"amount": amount, "date": day, "month": month, "comment": comment})
        print("Debt was added.")
        print()

        print("All debts:")
        for i, item in enumerate(self.debts_list, start=1):
            print(f"{i}. {item['amount']}: {item['date']} {item['month']}")
            if item["comment"]:
                print(f"Comment: {item['comment']}")
            else:
                print("--! No comment !--")
        print()


    def show_debts(self):
        self.total_debts = sum(item["amount"] for item in self.debts_list)
        print("==== DEBTS ====")
        print(f"Total debts: {self.total_debts}")
        print()
        print("==== DEBTS HISTORY ====")
        if not self.debts_list:
            print("Khanate has no debts")
        else:
            for debt in self.debts_list:
                print(f"Amount: {debt['amount']}")
                print(f"Date: {debt['date']} {debt['month']}")
                if debt["comment"]:
                    print(f"Comment: {debt['comment']}")
                else:
                    print("--! No comment !--")
                print("-"*30)
        print()


    def choice1(self):
        while True:
            print("1. Add debt")
            print("2. Pay debt")
            print("3. Show Debts")
            print("0. Exit")
            try:
                d = int(input("Choose option 0-3: "))
            except ValueError:
                print("Please enter a number (0-3)")
                print()
                continue
            print()
            
            if d == 1:
                self.add_debt()
            elif d == 2:
                self.pay_debt()
            elif d == 3:
                self.show_debts()
            elif d == 0:
                break
            else:
                print("Only 4 options (0-3)")
                print()




#0. Main Menu program
while True:
    Main_menu()
    try:
        main_choice = int(input("Enter the option 0-6: "))
        if main_choice == 1:
            Employees().run()
        elif main_choice == 2:
            print("There will be Meals program")
        elif main_choice == 3:
            ReviewList().choice()
        elif main_choice == 4:
            Weaknesses().run()
        elif main_choice == 5:
            Monitoring().choice()
        elif main_choice == 6:
            Debts().choice1()
        elif main_choice == 0:
            print("Good bye.")
            break
        else:
            print("Please enter a number 0-6")
    except ValueError:
        print("Please enter a number 0-6")
