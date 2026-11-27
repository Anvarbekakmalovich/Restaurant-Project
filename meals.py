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
                "bolonze": {"name": "Болоньезе с буратой", "price": 160000},
                "karakat": {"name": "Паста с чернилами каракатицы", "price": 220000},
            },
            "Стейк": {
                "sichimi": {"name": "Стейк Си-чими", "price": 160000},
                "ribay": {"name": "Стейк Khanate Рибай", "price": 320000},
                "bonsteyk": {"name": "Бон стейк", "price": 175000},
                "fistash": {"name": "Каре-ягненка с фисташками", "price": 180000},
                "karry": {"name": "Цыпленок карри", "price": 130000},
                "kuska": {"name": "Кусковой (говядина) 100 гр", "price": 20000},
                "barani": {"name": "Кусковой (баранина) 100 гр", "price": 20000},
                "chik": {"name": "Куриная грудка 100 гр", "price": 16000},
                "kril": {"name": "Куриные крылья 150 гр", "price": 18000},
                "sheep": {"name": "Семечки из баранины 100 гр", "price": 22000},
                "kebab": {"name": "Сетка кабоб 300 гр", "price": 110000},
                "koreka": {"name": "Баранья корейка 350 гр", "price": 140000},
                "mix": {"name": "Ханский микс", "price": 250000},
                "mant": {"name": "Манты с говядиной 6 шт", "price": 55000},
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
        number = 1
        for category, items in self.menu.items():
            print(category + ":")
            for key, meal in items.items():
                print(f"  {number}. {meal['name']} - {meal['price']}")
                number += 1
            print()

    def ask_number(self, text):
        items = self.get_items()
        if not items:
            print("No meals yet")
            return 0
        number = input(text)
        if number.isdigit() and 1 <= int(number) <= len(items):
            return int(number)
        if number != "0":
            print("Incorrect number.")
        return 0

    def add_meal(self):
        categories = list(self.menu.keys())
        for i, category in enumerate(categories, 1):
            print(f"{i}. {category}")
        choice = input("Which category (1-3): ")
        if not (choice.isdigit() and 1 <= int(choice) <= len(categories)):
            print("Incorrect category.")
            return
        category = categories[int(choice) - 1]

        name = input("Name: ")
        price = input("Price: ")
        if not price.isdigit():
            print("Price must be a number.")
            return

        key = name.lower().replace(" ", "_")
        self.menu[category][key] = {"name": name, "price": int(price)}
        print("Meal added.")

    def edit_meal(self):
        number = self.ask_number("Which meal to edit (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        name = input(f"New name ({meal['name']}): ")
        price = input(f"New price ({meal['price']}): ")
        if name != "":
            meal["name"] = name
        if price.isdigit():
            meal["price"] = int(price)
        print("Meal updated.")

    def remove_meal(self):
        number = self.ask_number("Which meal to remove (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        answer = input("Remove this meal? (y/n): ")
        if answer.lower() == "y":
            del self.menu[category][key]
            print("Meal removed.")
        else:
            print("Cancelled.")

    def run(self):
        while True:
            self.show_list()
            print()
            print("1. Edit meal")
            print("2. Add meal")
            print("3. Remove meal")
            print("0. Exit")
            choice = input("Choose one: ")

            if choice == "1":
                self.edit_meal()
            elif choice == "2":
                self.add_meal()
            elif choice == "3":
                self.remove_meal()
            elif choice == "0":
                break
            else:
                print("Incorrect choice.")


Meals().run()