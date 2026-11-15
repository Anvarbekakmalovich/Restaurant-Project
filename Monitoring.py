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

        if total_days > 0:
            average = total_income / total_days
        else:
            average = 0

        print("==== MONITORING ====")
        print(f"Balance: {self.balance}")
        print(f"Total income: {total_income}")
        print(f"Total outcome: {total_outcome}")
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


if __name__ == "__main__":
    Monitoring().choice()

    