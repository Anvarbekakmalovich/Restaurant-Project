MONTHS = {
    "January": 31, "February": 29, "March": 31, "April": 30,
    "May": 31, "June": 30, "July": 31, "August": 31,
    "September": 30, "October": 31, "November": 30, "December": 31,
}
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
                print("Amount must be a whole number greater than 0.")
                continue
            return int(number)

    def ask_month(self):
        while True:
            month = input("Enter the month of the debt: ").strip().capitalize()
            if month in MONTHS:
                return month
            print("Please enter a valid month name, e.g. March.")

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
            all_paid = input("Are all debts paid? (yes/no) ").lower().strip()
            if all_paid == "yes":
                self.debts_list.clear()
                print("All debts are paid!")
                print()
                return
            elif all_paid == "no":
                break
            print("Please enter only yes or no.")
        print()
        self.show_debts()
        while True:
            number = input("Which debt is paid? (0 to cancel) ").strip()
            if number == "0":
                print("Cancelled.")
                print()
                return
            if not (number.isdecimal() and 1 <= int(number) <= len(self.debts_list)):
                print("No debt with that number.")
                continue
            number = int(number)
            print()
            break

        paid = self.debts_list[number - 1]
        print(f"Amount: {paid['amount']:,}")
        print(f"The debt was taken on {paid['date']} {paid['month']} {paid['year']}")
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
                    paid_part = input("Enter the amount paid (0 to cancel): ").strip()
                    if paid_part == "0":
                        print("Cancelled.")
                        print()
                        return
                    if not (paid_part.isdecimal() and int(paid_part) > 0):
                        print("Amount must be a whole number greater than 0.")
                        continue
                    paid_part = int(paid_part)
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
                    print(f"Remaining: {paid['amount']:,}")
                    print()
                return
            else:
                print("Only yes or no")
            print()


    def add_debt(self):
        amount = self.ask_number("Enter amount of new debt: ")
        comment = input("Enter the comment (press ENTER to skip): ").strip()
        print()

        while True:
            when = input("Was the debt taken today? (yes/no) ").lower().strip()
            if when in ("yes", "no"):
                break
            print("Only yes or no")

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
                print(f"Year must be a whole number from 2000 to {self.year}.")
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
                print("The date cannot be in the future.")

        self.debts_list.append({"amount": amount, "date": day, "month": month, "year": year, "comment": comment})
        print("Debt was added.")
        print()

        print("All debts:")
        for i, item in enumerate(self.debts_list, start=1):
            print(f"{i}. {item['amount']:,}: {item['date']} {item['month']} {item['year']}")
            if item["comment"]:
                print(f"Comment: {item['comment']}")
            else:
                print("--! No comment !--")
        print()


    def show_debts(self):
        total_debts = sum(item["amount"] for item in self.debts_list)
        print("==== DEBTS ====")
        print(f"Total debts: {total_debts:,}")
        print()
        print("==== DEBTS HISTORY ====")
        if not self.debts_list:
            print("Khanate has no debts")
        else:
            for i, debt in enumerate(self.debts_list, start=1):
                print(f"{i}. Amount: {debt['amount']:,}")
                print(f"Date: {debt['date']} {debt['month']} {debt['year']}")
                if debt["comment"]:
                    print(f"Comment: {debt['comment']}")
                else:
                    print("--! No comment !--")
                print("-"*30)
        print()


    def run(self):
        while True:
            print("1. Add debt")
            print("2. Pay debt")
            print("3. Show debts")
            print("0. Back")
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

if __name__ == "__main__":
    Debts().run()
