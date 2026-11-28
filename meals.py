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
            print("No meals yet.")
            return
        number = 1
        for category, items in self.menu.items():
            if not items:
                continue
            print(category + ":")
            for key, meal in items.items():
                print(f"  {number}. {meal['name']} - {meal['price']:,}")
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
            print("No meals yet.")
            return 0
        number = input(text).strip()
        if number.isdecimal() and 1 <= int(number) <= len(items):
            return int(number)
        if number != "0":
            print("Incorrect number.")
        return 0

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
                print(f"{i}. {category}")
            choice = input(f"Which category (1-{len(categories)}, 0 to cancel): ").strip()
            if choice == "0":
                print("Cancelled.")
                return
            if not (choice.isdecimal() and 1 <= int(choice) <= len(categories)):
                print("Incorrect category.")
                continue
            category = categories[int(choice) - 1]
            while True:
                name = input("Name: ").strip()
                if not name:
                    print("Name cannot be empty.")
                    continue
                break
            while True:
                price = self.read_price("Price: ")
                if price is None:
                    print("Price must be a positive whole number.")
                    continue
                break

            key = self.make_key(category, name)
            self.menu[category][key] = {"name": name, "price": price}
            print("Meal added.")
            break

    def edit_meal(self):
        number = self.ask_number("Which meal to edit (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        name = input(f"New name ({meal['name']}), Enter to keep: ").strip()
        price_text = input(f"New price ({meal['price']:,}), Enter to keep: ").strip()

        new_price = meal["price"]
        if price_text:
            if price_text.isdecimal() and int(price_text) > 0:
                new_price = int(price_text)
            else:
                print("Price must be a positive whole number. Nothing changed.")
                return
        if name:
            meal["name"] = name
        meal["price"] = new_price
        print("Meal updated.")

    def remove_meal(self):
        number = self.ask_number("Which meal to remove (0 to cancel): ")
        if number == 0:
            return
        category, key, meal = self.get_items()[number - 1]
        while True:
            answer = input(f"Remove {meal['name']}? (yes/no): ").lower().strip()
            if answer == "yes":
                self.menu[category].pop(key)
                print("Meal removed.")
                return
            if answer == "no":
                print("Cancelled.")
                return
            print("Please enter only yes or no.")

    def run(self):
        self.show_list()
        while True:
            print()
            print("1. Edit meal")
            print("2. Add meal")
            print("3. Remove meal")
            print("4. Show menu")
            print("0. Back")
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
                print("Incorrect choice.")

if __name__ == "__main__":
    Meals().run()
