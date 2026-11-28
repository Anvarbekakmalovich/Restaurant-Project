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
                print("Amount must be a whole number greater than 0.")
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
                    print(f"Year must be a whole number from 2000 to {self.year}.")
            else:
                print("Please type yes or no")

    def income1(self, income, period, label, days):
        self.income_list.append(
            {"amount": income, "period": period, "label": label, "days": days}
        )
        self.balance = self.balance + income
        print("Income was added to the balance.")
        print(f"Balance: {self.balance:,}")
        print()

    def range_day(self, income):
        print(f"Income for the day: {income:,.2f}")

    def range_week(self, income):
        week_average = income / 7
        print(f"Daily average income for this week: {week_average:,.2f}")

    def range_month(self, income, name, days):
        month_average = income / days
        print(f"Daily average income for {name}: {month_average:,.2f}")

    def range_year(self, income, year, days):
        year_average = income / days
        print(f"Daily average income for {year}: {year_average:,.2f}")

    def add_income_menu(self):
        inc = self.ask_number("Enter income: ")

        while True:
            long = input("Is this income for a day, week, month or year? ").lower().strip()
            if long in ("day", "week", "month", "year"):
                break
            print("Please type day, week, month or year.")

        days = DAYS[long]
        label = ""
        if long == "month":
            while True:
                label = input("Which month? ").strip().capitalize()
                if label in MONTHS:
                    break
                print("Please enter a valid month name, e.g. March.")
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
        print("The expense was deducted from the balance.")
        print(f"Balance: {self.balance:,}")
        print()

    def add_outcome_menu(self):
        out = self.ask_number("Enter expense: ")
        if out > self.balance:
            print(f"Insufficient funds! Balance: {self.balance:,}.")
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
        print(f"Balance: {self.balance:,}")
        print(f"Total income: {total_income:,}")
        print(f"Total expenses: {total_outcome:,}")
        print(f"Net income (after expenses): {grand_income:,}")
        print(f"Average daily income (all entries): {average:,.2f}")
        print()

        if self.income_list:
            print("Income history:")
            for item in self.income_list:
                text = item["period"]
                if item["label"] != "":
                    text = text + " " + item["label"]
                print(f"- {item['amount']:,}: {text}")
            print()

        if self.outcome_list:
            print("Expense history:")
            for item in self.outcome_list:
                print(f"- {item['amount']:,}: {item['comment']}")
            print()

    def run(self):
        while True:
            print("1. Add income")
            print("2. Add expense")
            print("3. Show balance")
            print("0. Back")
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
                break
            else:
                print("Only 4 options (0-3)")
                print()

if __name__ == "__main__":
    Monitoring().run()
