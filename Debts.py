import json
import os

# Saved next to this script, so it works no matter where you run it from
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "debts.json")

MONTHS = {
    "January": 31, "February": 29, "March": 31, "April": 30,
    "May": 31, "June": 30, "July": 31, "August": 31,
    "September": 30, "October": 31, "November": 30, "December": 31,
}
class Debts:
    def __init__(self, year=2026, today=18, month="November", total_debts=0):
        self.debts_list = self.load()
        self.year = year
        self.today = today
        self.month = month
        self.total_debts = total_debts

    def load(self):
        if not os.path.exists(FILE):
            return []
        try:
            with open(FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except (json.JSONDecodeError, OSError):
            print("Could not read debts.json, starting with an empty list.")
            print()
            return []
        return data if isinstance(data, list) else []

    def save(self):
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump(self.debts_list, f, indent=4, ensure_ascii=False)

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

        number = int(self.ask_number("Which debt is paid? "))
        if not 1 <= number <= len(self.debts_list):
            print("No debt with that number.")
            return
        print()

        paid = self.debts_list[number - 1]
        print(f"Amount: {paid['amount']}")
        print(f"Debt was taken in {paid['date']} {paid['month']}")
        if paid["comment"]:
            print(f"Comment: {paid['comment']}")
        else:
            print("--! No comment !--")

        while True:
            full = input("Is this debt paid fully? (yes/no) ").lower().strip()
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
                paid["amount"] -= paid_part
                if paid["amount"] == 0:
                    self.debts_list.pop(number - 1)
                    print("Debt fully paid and removed.")
                else:
                    print(f"Remaining: {paid['amount']}")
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
        for debt in self.debts_list:
            print(f"Amount: {debt['amount']}")
            print(f"Date: {debt['date']} {debt['month']}")
            if debt["comment"]:
                print(f"Comment: {debt['comment']}")
            else:
                print("--! No comment !--")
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
                self.save()
            elif d == 2:
                self.pay_debt()
                self.save()
            elif d == 3:
                self.show_debts()
            elif d == 0:
                break
            else:
                print("Only 4 options (0-3)")
                print()


Debts().choice1()