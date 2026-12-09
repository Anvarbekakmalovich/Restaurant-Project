#Main Menu
def Main_menu():
    print()
    print("╔════════════════════════════════════════════╗")
    print("║       Welcome to Khanate Restaurant!       ║")
    print("╚════════════════════════════════════════════╝")
    print("               🍽️  ✨  🥘  ✨  🍽️")
    print("   [1]  👥 Employees and salaries")
    print("   [2]  🍲 Meals")
    print("   [3]  ⭐ Customer reviews")
    print("   [4]  🔧 Weaknesses")
    print("   [5]  📊 Monitoring (Finances)")
    print("   [6]  💳 Debts")
    print("   [0]  🚪 Exit")
    print("───────────────────────────────")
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
        print("╔════════════════════════════════════════════════════════════════════════════════════════════════════╗")
        print("║                                       EMPLOYEES AND SALARIES                                       ║")
        print("╚════════════════════════════════════════════════════════════════════════════════════════════════════╝")
        print("─" * 100)
        if not self.employees:
            print("💡 No employees yet.")
            print("─" * 100)
        for emp_id, data in self.employees.items():
            print(f"🆔 ID: {emp_id}  │  👤 Name: {data['name']}  │  💼 Profession: {data['profession']}  │  🏢 Department: {data['department']}  │  💰 Salary: {data['salary']:,}")
            print("─" * 100)

    def ask_text(self, text):
        value = input(text).strip()
        while value == "":
            print("❌ This cannot be empty.")
            value = input(text).strip()
        return value

    def ask_number(self, text):
        value = input(text).strip()
        while not (value.isdecimal() and int(value) > 0):
            print("❌ Please enter a number greater than 0.")
            value = input(text).strip()
        return int(value)

    def ask_id(self):
        while True:
            value = input("Enter employee ID (0 to cancel): ").strip()
            if value.isdecimal() and int(value) in self.employees:
                return int(value)
            if value != "0":
                print("❌ There is no employee with this ID.")
                continue
            return None

    def hire(self):
        name = self.ask_text("Enter the new employee's full name: ")
        profession = self.ask_text("Enter the new employee's profession: ")
        department = self.ask_text("Enter the new employee's department: ")
        salary = self.ask_number("Enter the new employee's salary: ")
        self.employees[self.next_id] = {"name": name, "profession": profession, "department": department, "salary": salary}
        print(f"✅ New employee {name} has been hired. ID: {self.next_id}")
        self.next_id += 1

    def edit(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        data = self.employees[emp_id]
        print("💡 Press Enter to keep the old value.")
        name = input(f"Name [{data['name']}]: ").strip()
        profession = input(f"Profession [{data['profession']}]: ").strip()
        department = input(f"Department [{data['department']}]: ").strip()
        while True:
            salary = input(f"Salary [{data['salary']:,}]: ").strip()
            if salary == "":
                break
            if salary.isdecimal() and int(salary) > 0:
                break
            print("❌ Salary must be a whole number greater than 0.")
        if name != "":
            data["name"] = name
        if profession != "":
            data["profession"] = profession
        if department != "":
            data["department"] = department
        if salary != "":
            data["salary"] = int(salary)
        print(f"✅ Employee {emp_id} has been updated.")

    def fire(self):
        emp_id = self.ask_id()
        if emp_id is None:
            return
        name = self.employees[emp_id]["name"]
        while True:
            answer = input(f"Fire {name}? (yes/no): ").strip().lower()
            if answer == "yes":
                del self.employees[emp_id]
                print(f"✅ {name} has been fired.")
                return
            if answer == "no":
                print("🚫 Cancelled.")
                return
            print("❌ Please enter only yes or no.")

    def run(self):
        while True:
            self.show()
            print("───────────────────────────────")
            print("   [1]  ➕ Hire employee")
            print("   [2]  📝 Edit employee")
            print("   [3]  ❌ Fire employee")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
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
                print("❌ There are only 4 options!")



#2. Meals program
class Meals:
    def __init__(self):
        self.menu = {
            "Дары моря": {
                "salmon_steak": {"name": "Стейк из лосося", "price": 190000},
                "dorado": {"name": "Дорадо со спаржей", "price": 90000},
                "rice": {"name": "Черная треска с диким рисом", "price": 160000},
                "set_seafood": {"name": "Khanate seafood set", "price": 165000},
                "rulet": {"name": "Рулет Си-Боль", "price": 180000},
            },
            "Паста": {
                "trufel": {"name": "Паста с трюфельным маслом", "price": 190000},
                "alfredo": {"name": "Паста альфредо", "price": 90000},
                "bolonze": {"name": "Болоньезе с бурратой", "price": 160000},
                "karakat": {"name": "Паста с чернилами каракатицы", "price": 220000},
            },
            "Стейк": {
                "sichimi": {"name": "Стейк Си-чими", "price": 160000},
                "ribay": {"name": "Стейк Khanate Рибай", "price": 320000},
                "bonsteyk": {"name": "Бон стейк", "price": 175000},
                "fistash": {"name": "Каре ягнёнка с фисташками", "price": 180000},
                "karry": {"name": "Цыпленок карри", "price": 130000},
                "kuska": {"name": "Кусковой шашлык (говядина) 100 г", "price": 20000},
                "barani": {"name": "Кусковой шашлык (баранина) 100 г", "price": 20000},
                "chik": {"name": "Куриная грудка 100 г", "price": 16000},
                "kril": {"name": "Куриные крылья 150 г", "price": 18000},
                "sheep": {"name": "Семечки из баранины 100 г", "price": 22000},
                "kebab": {"name": "Сетка кабоб 300 г", "price": 110000},
                "koreka": {"name": "Баранья корейка 350 г", "price": 140000},
                "mix": {"name": "Ханский микс", "price": 250000},
                "mant": {"name": "Манты с говядиной 6 шт", "price": 35000},
                "xan": {"name": "Манты ханские 20 шт", "price": 55000},
            },
        }

    def get_items(self):
        result = []
        for category, items in self.menu.items():
            for key, meal in items.items():
                result.append((category, key, meal))
        return result

    def show_list(self):
        if not self.get_items():
            print("💡 No meals yet.")
            return
        number = 1
        for category, items in self.menu.items():
            if not items:
                continue
            print("═══════════════ 🍲 🍲 🍲 ═══════════════")
            print(category + " 🍴")
            for key, meal in items.items():
                print(f"  {number}. {meal['name']}  ➜  💵 {meal['price']:,}")
                number += 1
            print()

    @staticmethod
    def read_price(text):
        """Return a positive int price, or None if the input is invalid."""
        price = input(text).strip()
        if price.isdecimal() and int(price) > 0:
            return int(price)
        return None

    def ask_number(self, text):
        items = self.get_items()
        if not items:
            print("💡 No meals yet.")
            return 0
        while True:
            number = input(text).strip()
            if not number.isdecimal():
                print("❌ Please enter a whole number only.")
                continue
            number = int(number)
            if number <= len(items):  # 0 = cancel, 1..len = a meal
                return number
            print("❌ No meal found.")

    def make_key(self, category, name):
        base = name.lower().replace(" ", "_")
        key, n = base, 2
        while key in self.menu[category]:
            key = f"{base}_{n}"
            n += 1
        return key

    def add_meal(self):
        while True:
            categories = list(self.menu.keys())
            for i, category in enumerate(categories, 1):
                print(f"  [{i}]  {category}")
            choice = input(f"Which category (1-{len(categories)}, 0 to cancel): ").strip()
            if choice == "0":
                print("🚫 Cancelled.")
                return
            if not (choice.isdecimal() and 1 <= int(choice) <= len(categories)):
                print("❌ Incorrect category.")
                continue
            category = categories[int(choice) - 1]
            while True:
                name = input("Name: ").strip()
                if not name:
                    print("❌ Name cannot be empty.")
                    continue
                break
            while True:
                price = self.read_price("Price: ")
                if price is None:
                    print("❌ Price must be a positive whole number.")
                    continue
                break

            key = self.make_key(category, name)
            self.menu[category][key] = {"name": name, "price": price}
            print("✅ Meal added.")
            break

    def edit_meal(self):
        number = self.ask_number("Which meal to edit (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        name = input(f"New name [{meal['name']}] (Enter to keep): ").strip()
        while True:
            price_text = input(f"New price ({meal['price']:,}), Enter to keep: ").strip()
            if price_text == "":
                break
            if price_text.isdecimal() and int(price_text) > 0:
                meal["price"] = int(price_text)
                break
            print("❌ Price must be a positive whole number.")
        if name:
            meal["name"] = name
        print("✅ Meal updated.")

    def remove_meal(self):
        number = self.ask_number("Which meal to remove (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        while True:
            answer = input(f"Remove {meal['name']}? (yes/no): ").lower().strip()
            if answer == "yes":
                self.menu[category].pop(key)
                print("✅ Meal removed.")
                return
            if answer == "no":
                print("🚫 Cancelled.")
                return
            print("❌ Please enter only yes or no.")

    def run(self):
        while True:
            print()
            print("───────────────────────────────")
            print("   [1]  📝 Edit meal")
            print("   [2]  ➕ Add meal")
            print("   [3]  ❌ Remove meal")
            print("   [4]  📖 Show menu")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
            choice = input("Choose one: ").strip()

            if choice == "1":
                self.edit_meal()
            elif choice == "2":
                self.add_meal()
            elif choice == "3":
                self.remove_meal()
            elif choice == "4":
                self.show_list()
            elif choice == "0":
                break
            else:
                print("❌ Incorrect choice.")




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
            print("💡 No reviews yet.")
            print()
            return

        print("╔══════════════════════════════════════════════════╗")
        print("║          CUSTOMER REVIEW LIST (Khanate)          ║")
        print("╚══════════════════════════════════════════════════╝")

        for i, item in enumerate(self.reviews, start=1):
            if item["author"] != "":
                print(f"👤 #{i}  {item['author']}")
            else:
                print(f"👤 #{i}  Anonymous")

            print(f"    ⭐ Rating: {item['rating']}  │  📅 Date: {item['date']}")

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
                print()
                print(f"    ↳ 💬 Response: {item['response']}")

            print("─"*50)
        print()

    def respond_menu(self):
        self.show_reviews()
        while True:
            try:
                review_number = int(input("Enter the review number to respond to (0 to exit): "))
            except ValueError:
                print("❌ Please enter a valid number!")
                print()
                continue

            if 1 <= review_number <= len(self.reviews):
                review = self.reviews[review_number - 1]
                if review["response"] != "":
                    while True:
                        answer = input("This review already has a response. Replace it? (yes/no): ").strip().lower()
                        if answer in ("yes", "no"):
                            break
                        print("❌ Please enter only yes or no.")
                    if answer == "no":
                        print("🚫 Cancelled.")
                        print()
                        break
                reply_text = input("Enter your response: ").strip()
                while reply_text == "":
                    print("❌ Response cannot be empty.")
                    reply_text = input("Enter your response: ").strip()
                review["response"] = reply_text
                print("✅ Response added successfully!")
                print()
                break
            elif review_number == 0:
                break
            else:
                print("❌ Invalid review number!")
                print()

    def show_responses(self):
        has_response = False
        for item in self.reviews:
            if item["response"] != "":
                has_response = True
                break

        if not has_response:
            print("💡 No responses yet.")
            print()
            return

        print("╔══════════════════════════════════════════════════╗")
        print("║               RESPONSES (Khanate)                ║")
        print("╚══════════════════════════════════════════════════╝")

        for i, item in enumerate(self.reviews, start=1):
            if item["response"] != "":
                if item["author"] != "":
                    print(f"👤 #{i}  {item['author']}")
                else:
                    print(f"👤 #{i}  Anonymous")

                print(f"    ⭐ Rating: {item['rating']}  │  📅 Date: {item['date']}")
                print()
                print("    💬 Response:")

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

                print("─"*50)
        print()

    def run(self):
        while True:
            print("───────────────────────────────")
            print("   [1]  📖 Show reviews")
            print("   [2]  💬 Respond to review")
            print("   [3]  📨 Show responses")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
            try:
                c = int(input("Choose option 0-3: "))
            except ValueError:
                print("❌ Please enter a number (0-3)")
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
                print("❌ Only 4 options (0-3)")
                print()




#4. Weaknesses
class Weaknesses:
    def __init__(self):
        self.problems = [
            "Several chairs are broken",
            "Old menu design",
            "Outdated building design",
            "Lack of space for a children's playground on the ground floor",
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
            solution = input(f'How was "{problem}" solved? (0 to stop): ').strip()
            if solution == "0":
                return ""
            if solution == "":
                print("❌ Please enter a solution.")
                continue
            return solution

    def show(self):
        if not self.problems:
            print("🎉 No problems found!")
            print()
        else:
            print("╔════════════════════════════════════════╗")
            print("║               WEAKNESSES               ║")
            print("╚════════════════════════════════════════╝")
            for i, problem in enumerate(self.problems, start=1):
                print(f"{i}. 🔸 {problem}")
            print("─" * 40)
            print()

    def show_history(self):
        if not self.history:
            print("╔════════════════════════════════════════╗")
            print("║            HISTORY IS EMPTY            ║")
            print("╚════════════════════════════════════════╝")
            print()
            return
        print("╔════════════════════════════════════════╗")
        print("║                HISTORY                 ║")
        print("╚════════════════════════════════════════╝")
        for i, (problem, solution) in enumerate(self.history, start=1):
            print(f"{i}. ❗ Problem: {problem}")
            print(f"   ✅ Solution: {solution}")
        print("─" * 40)
        print()

    def solve_all(self):
        if not self.problems:
            print("🎉 No problems found!")
            print()
            return
        while True:
            answer = input("Mark all problems as solved? (yes/no): ").strip().lower()
            if answer == "yes":
                solved = 0
                for problem in self.problems:
                    solution = self.ask_solution(problem)
                    if solution == "":
                        break
                    self.history.append((problem, solution))
                    solved += 1
                self.problems = self.problems[solved:]
                if self.problems:
                    print(f"💡 Stopped. {solved} problem(s) marked as solved.")
                else:
                    print("🎉 All problems are solved.")
                print()
                break
            elif answer == "no":
                print("💡 No problems were marked as solved.")
                print()
                break
            else:
                print("❌ Please enter only yes or no.")

    def solve_one(self):
        if not self.problems:
            print("🎉 No problems found!")
            print()
            return
        while True:
            try:
                number = int(input("Which problem is solved? (0 to exit): "))
            except ValueError:
                print("❌ Please enter numbers only.")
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
                        if solution == "":
                            print("🚫 Cancelled.")
                            break
                        self.history.append((problem, solution))
                        self.problems.pop(number - 1)
                        print("✅ Problem marked as solved.")
                        print()
                        break
                    elif sure == "no":
                        print("💡 Problem is not solved.")
                        break
                    else:
                        print("❌ Please enter only yes or no.")
                if not self.problems:
                    print("🎉 All problems are solved!")
                    print()
                    break
            else:
                print("❌ Problem not found.")

    def add(self):
        while True:
            text = input("Enter new weakness (0 to cancel): ").strip()
            if text == "":
                print("❌ Please enter a weakness.")
                print()
                continue
            if text == "0":
                print("🚫 Cancelled.")
                print()
                return
            if text.lower() in [problem.lower() for problem in self.problems]:
                print("❌ This weakness is already on the list. Try another one.")
                print()
                continue
            self.problems.append(text)
            print("✅ Weakness added.")
            print()
            break

    def run(self):
        while True:
            print()
            self.show()
            print()
            print("───────────────────────────────")
            print("   [1]  ✅ Mark all problems as solved")
            print("   [2]  🔧 Mark a problem as solved")
            print("   [3]  ➕ Add a weakness")
            print("   [4]  📜 Show history")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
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
                print("❌ Please choose 0-4")



#5. Monitoring
DAYS = {"day": 1, "week": 7, "month": 30, "year": 365}
MONTHS = {
    "January": 31, "February": 28, "March": 31, "April": 30,
    "May": 31, "June": 30, "July": 31, "August": 31,
    "September": 30, "October": 31, "November": 30, "December": 31,
}


class Monitoring:
    def __init__(self, year=2026, balance=0):
        self.balance = balance
        self.year = year
        self.income_list = []
        self.outcome_list = []

    def ask_number(self, text):
        while True:
            number = input(text).strip()
            if not (number.isdecimal() and int(number) > 0):
                print("❌ Amount must be a whole number greater than 0.")
                continue
            return int(number)

    def ask_year(self):
        while True:
            answer = input("Is this income for the current year? (yes/no) ").lower().strip()
            if answer == "yes":
                return self.year
            elif answer == "no":
                while True:
                    year = input("Enter the year of this income: ").strip()
                    if year.isdecimal() and 2000 <= int(year) <= self.year:
                        return int(year)
                    print(f"❌ Year must be a whole number from 2000 to {self.year}.")
            else:
                print("❌ Please type yes or no")

    def income1(self, income, period, label, days):
        self.income_list.append(
            {"amount": income, "period": period, "label": label, "days": days}
        )
        self.balance = self.balance + income
        print("✅ Income was added to the balance.")
        print(f"💰 Balance: {self.balance:,}")
        print()

    def range_day(self, income):
        print(f"📅 Income for the day: {income:,.2f}")

    def range_week(self, income):
        week_average = income / 7
        print(f"📅 Daily average income for this week: {week_average:,.2f}")

    def range_month(self, income, name, days):
        month_average = income / days
        print(f"📅 Daily average income for {name}: {month_average:,.2f}")

    def range_year(self, income, year, days):
        year_average = income / days
        print(f"📅 Daily average income for {year}: {year_average:,.2f}")

    def add_income_menu(self):
        inc = self.ask_number("Enter income: ")

        while True:
            long = input("Is this income for a day, week, month or year? ").lower().strip()
            if long in ("day", "week", "month", "year"):
                break
            print("❌ Please type day, week, month or year.")

        days = DAYS[long]
        label = ""
        if long == "month":
            while True:
                label = input("Which month? ").strip().capitalize()
                if label in MONTHS:
                    break
                print("❌ Please enter a valid month name, e.g. March.")
            days = MONTHS[label]
            if label == "February" and self.year % 4 == 0 and (self.year % 100 != 0 or self.year % 400 == 0):
                days = 29
        elif long == "year":
            year = self.ask_year()
            label = str(year)
            if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
                days = 366

        self.income1(inc, long, label, days)

        if long == "day":
            self.range_day(inc)
        elif long == "week":
            self.range_week(inc)
        elif long == "month":
            self.range_month(inc, label, days)
        else:
            self.range_year(inc, label, days)
        print()

    def outcome1(self, outcome, comment):
        self.outcome_list.append({"amount": outcome, "comment": comment})
        self.balance = self.balance - outcome
        print("✅ The expense was deducted from the balance.")
        print(f"💰 Balance: {self.balance:,}")
        print()

    def add_outcome_menu(self):
        if self.balance <= 0:
            print(f"❌ Insufficient funds! Balance: {self.balance:,}.")
            print()
            return
        while True:
            out = input("Enter expense (0 to cancel): ").strip()
            if out == "0":
                print("🚫 Cancelled.")
                print()
                return
            if not (out.isdecimal() and int(out) > 0):
                print("❌ Amount must be a whole number greater than 0.")
                continue
            out = int(out)
            if out > self.balance:
                print(f"❌ Insufficient funds! Balance: {self.balance:,}. Enter a smaller amount.")
                continue
            break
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

        print("╔════════════════════════════════════════════╗")
        print("║                 MONITORING                 ║")
        print("╚════════════════════════════════════════════╝")
        print(f"💰 Balance: {self.balance:,}")
        print(f"💵 Total income: {total_income:,}")
        print(f"💸 Total expenses: {total_outcome:,}")
        print(f"📈 Net income (after expenses): {grand_income:,}")
        print(f"📅 Average daily income (all entries): {average:,.2f}")
        print("───────────────────────────────")
        print()

        if self.income_list:
            print("📈 Income history:")
            for item in self.income_list:
                text = item["period"]
                if item["label"] != "":
                    text = text + " " + item["label"]
                print(f"➕ {item['amount']:,}: {text}")
            print()

        if self.outcome_list:
            print("📉 Expense history:")
            for item in self.outcome_list:
                print(f"➖ {item['amount']:,}: {item['comment']}")
            print()

    def run(self):
        while True:
            print("───────────────────────────────")
            print("   [1]  💵 Add income")
            print("   [2]  💸 Add expense")
            print("   [3]  📊 Show balance")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
            try:
                c = int(input("Choose option 0-3: "))
            except ValueError:
                print("❌ Please enter a number (0-3)")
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
                break
            else:
                print("❌ Only 4 options (0-3)")
                print()




#6. Debts
class Debts:
    def __init__(self, year=2026, today=18, month="November"):
        self.debts_list = []
        self.year = year
        self.today = today
        self.month = month

    def ask_number(self, text):
        while True:
            number = input(text).strip()
            if not (number.isdecimal() and int(number) > 0):
                print("❌ Amount must be a whole number greater than 0.")
                continue
            return int(number)

    def ask_month(self):
        while True:
            month = input("Enter the month of the debt: ").strip().capitalize()
            if month in MONTHS:
                return month
            print("❌ Please enter a valid month name, e.g. March.")

    def ask_day(self, txt, max_day):
        while True:
            try:
                day = int(input(txt))
            except ValueError:
                print("❌ Please enter a whole number.")
                continue
            if not 1 <= day <= max_day:
                print(f"❌ Day must be between 1 and {max_day}.")
                continue
            return day


    def pay_debt(self):
        if not self.debts_list:
            print("💡 No debts to pay.")
            return

        while True:
            all_paid = input("Are all debts paid? (yes/no) ").lower().strip()
            if all_paid == "yes":
                self.debts_list.clear()
                print("🎉 All debts are paid!")
                print()
                return
            elif all_paid == "no":
                break
            print("❌ Please enter only yes or no.")
        print()
        self.show_debts()
        while True:
            number = input("Which debt is paid? (0 to cancel) ").strip()
            if number == "0":
                print("🚫 Cancelled.")
                print()
                return
            if not (number.isdecimal() and 1 <= int(number) <= len(self.debts_list)):
                print("❌ No debt with that number.")
                continue
            number = int(number)
            print()
            break

        paid = self.debts_list[number - 1]
        print(f"💵 Amount: {paid['amount']:,}")
        print(f"📅 The debt was taken on {paid['date']} {paid['month']} {paid['year']}")
        if paid["comment"]:
            print(f"📝 Comment: {paid['comment']}")
        else:
            print("📝 No comment")

        while True:
            full = input("Is this debt paid fully? (yes/no) ").lower().strip()
            print()
            if full == "yes":
                self.debts_list.pop(number - 1)
                print("✅ Debt fully paid and removed.")
                print()
                return
            elif full == "no":
                while True:
                    paid_part = input("Enter the amount paid (0 to cancel): ").strip()
                    if paid_part == "0":
                        print("🚫 Cancelled.")
                        print()
                        return
                    if not (paid_part.isdecimal() and int(paid_part) > 0):
                        print("❌ Amount must be a whole number greater than 0.")
                        continue
                    paid_part = int(paid_part)
                    if paid_part > paid["amount"]:
                        print("❌ Paid amount is bigger than the debt.")
                        print()
                        continue
                    break
                paid_percent = 100/paid["amount"] * paid_part
                paid["amount"] -= paid_part
                if paid["amount"] == 0:
                    self.debts_list.pop(number - 1)
                    print("✅ Debt fully paid and removed.")
                    print()
                else:
                    print()
                    print(f"✅ Debt {paid_percent:.2f}% paid")
                    print(f"📉 Remaining: {paid['amount']:,}")
                    print()
                return
            else:
                print("❌ Only yes or no")
            print()


    def add_debt(self):
        amount = self.ask_number("Enter amount of new debt: ")
        comment = input("Enter the comment (press ENTER to skip): ").strip()
        print()

        while True:
            when = input("Was the debt taken today? (yes/no) ").lower().strip()
            if when in ("yes", "no"):
                break
            print("❌ Only yes or no")

        if when == "yes":
            day = self.today
            month = self.month
            year = self.year
        else:
            while True:
                year = input("Enter the year of the debt: ").strip()
                if year.isdecimal() and 2000 <= int(year) <= self.year:
                    year = int(year)
                    break
                print(f"❌ Year must be a whole number from 2000 to {self.year}.")
            while True:
                month = self.ask_month()
                max_day = MONTHS[month]
                if month == "February" and year % 4 == 0 and (year % 100 != 0 or year % 400 == 0):
                    max_day = 29
                day = self.ask_day("Enter the day of the month: ", max_day)
                if year < self.year:
                    break
                for number, name in enumerate(MONTHS, start=1):
                    if name == month:
                        debt_month = number
                    if name == self.month:
                        this_month = number
                if debt_month < this_month or (debt_month == this_month and day <= self.today):
                    break
                print("❌ The date cannot be in the future.")

        self.debts_list.append({"amount": amount, "date": day, "month": month, "year": year, "comment": comment})
        print("✅ Debt was added.")
        print()

        print("📋 All debts:")
        for i, item in enumerate(self.debts_list, start=1):
            print(f"{i}. 💵 {item['amount']:,}  │  📅 {item['date']} {item['month']} {item['year']}")
            if item["comment"]:
                print(f"📝 Comment: {item['comment']}")
            else:
                print("📝 No comment")
        print()


    def show_debts(self):
        total_debts = sum(item["amount"] for item in self.debts_list)
        print("╔════════════════════════════════════════════╗")
        print("║                   DEBTS                    ║")
        print("╚════════════════════════════════════════════╝")
        print(f"💳 Total debts: {total_debts:,}")
        print()
        print("━━━━━━━━ DEBTS HISTORY ━━━━━━━━")
        if not self.debts_list:
            print("🎉 Khanate has no debts")
        else:
            for i, debt in enumerate(self.debts_list, start=1):
                print(f"{i}. 💵 Amount: {debt['amount']:,}")
                print(f"📅 Date: {debt['date']} {debt['month']} {debt['year']}")
                if debt["comment"]:
                    print(f"📝 Comment: {debt['comment']}")
                else:
                    print("📝 No comment")
                print("┄"*30)
        print()


    def run(self):
        while True:
            print("───────────────────────────────")
            print("   [1]  ➕ Add debt")
            print("   [2]  💳 Pay debt")
            print("   [3]  📖 Show debts")
            print("   [0]  🔙 Back")
            print("───────────────────────────────")
            try:
                d = int(input("Choose option 0-3: "))
            except ValueError:
                print("❌ Please enter a number (0-3)")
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
                print("❌ Only 4 options (0-3)")
                print()




#0. Main Menu program
if __name__ == "__main__":
    employees = Employees()
    meals = Meals()
    reviews = ReviewList()
    weaknesses = Weaknesses()
    monitoring = Monitoring()
    debts = Debts()
    while True:
        Main_menu()
        try:
            main_choice = int(input("Enter an option (0-6): "))
        except ValueError:
            print("❌ Please enter a number 0-6")
            continue
        if main_choice == 1:
            employees.run()
        elif main_choice == 2:
            meals.run()
        elif main_choice == 3:
            reviews.run()
        elif main_choice == 4:
            weaknesses.run()
        elif main_choice == 5:
            monitoring.run()
        elif main_choice == 6:
            debts.run()
        elif main_choice == 0:
            print("👋 Goodbye.")
            print("               👋  ✨  🥘  ✨  👋")
            break
        else:
            print("❌ Please enter a number 0-6")
