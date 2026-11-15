# Monitoring: Line-by-Line Explanation

This program is a small command-line **income and spending tracker**. You add income (for a day, week, month, or year), add spending, and view your balance and history. All data lives in memory only, so it is lost when the program exits.

---

## 1. The `DAYS` constant

```python
DAYS = {"day": 1, "week": 7, "month": 30, "year": 365}
```

| Line | Explanation |
|------|-------------|
| `DAYS = {...}` | A dictionary that maps each income period name to the number of days it covers. It is written in capitals because it is a constant (a value that should never change). A month is approximated as 30 days and a year as 365 (leap years are ignored). It is used later to calculate average daily income. |

---

## 2. The `Monitoring` class

```python
class Monitoring:
```

Defines a class that bundles together the data (balance, year, income and spending lists) and the actions (add income, add outcome, show report). Everything below is a method of this class.

---

### 2.1 `__init__`: the constructor

```python
def __init__(self, year=2026, balance=0):
    self.balance = balance
    self.year = year
    self.income_list = []
    self.outcome_list = []
```

| Line | Explanation |
|------|-------------|
| `def __init__(self, year=2026, balance=0):` | Runs automatically when you create a `Monitoring` object. `self` is the object itself. `year` and `balance` are optional parameters with defaults: the "current year" is 2026 and the starting balance is 0. |
| `self.balance = balance` | Stores the starting balance on the object so other methods can read and change it. |
| `self.year = year` | Stores the "current year", which is used when the user says an income belongs to the current year. |
| `self.income_list = []` | An empty list that will hold one dictionary per income entry. |
| `self.outcome_list = []` | An empty list that will hold one dictionary per spending entry. |

---

### 2.2 `ask_number`: ask for a positive amount

```python
def ask_number(self, text):
    while True:
        number = float(input(text))
        if number <= 0 or number == float("inf"):
            print("Amount must be a number greater than 0")
            continue
        return number
```

| Line | Explanation |
|------|-------------|
| `def ask_number(self, text):` | A helper method. `text` is the prompt shown to the user (for example `"Enter income: "`). |
| `while True:` | An infinite loop. It only stops when the function returns a valid number. |
| `number = float(input(text))` | Shows the prompt, reads what the user types (always a string), and converts it to a decimal number. **If the user types something that is not a number, `float()` raises a `ValueError` and the program crashes**, because there is no `try/except` here. |
| `if number <= 0 or number == float("inf"):` | Rejects zero, negative numbers, and infinity. (Note: `nan` is not caught by this check.) |
| `print("Amount must be a number greater than 0")` | Tells the user what went wrong. |
| `continue` | Jumps back to the start of the loop to ask again. |
| `return number` | Reached only for a valid number. Exits the loop and the function, handing the number back to the caller. |

---

### 2.3 `ask_year`: ask which year an income belongs to

```python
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
```

| Line | Explanation |
|------|-------------|
| `def ask_year(self):` | Method that returns the year to attach to a yearly income. |
| `while True:` | Keeps asking until a valid answer is given. |
| `answer = input(...).lower().strip()` | Reads the answer, converts it to lowercase (so `YES` and `Yes` work) and removes leading and trailing spaces. |
| `if answer == "yes":` | The user says the income is for the current year. |
| `return self.year` | Returns the stored current year (2026 by default) and exits. |
| `elif answer == "no":` | The user says it belongs to another year. |
| `year = int(input("Enter the year of this income: "))` | Asks for the year and converts it to an integer. A non-numeric entry raises `ValueError` and crashes the program. |
| `return year` | Returns that year. `self.year` is left unchanged, so the "current year" stays correct for later entries. |
| *(blank line)* | Just whitespace, with no effect on behavior. |
| `else:` | Any answer other than yes or no. |
| `print("Please type yes or no")` | Asks the user to try again. The loop repeats. |

---

### 2.4 `income1`: record an income entry

```python
def income1(self, income, period, label):
    days = DAYS[period]
    self.income_list.append(
        {"amount": income, "period": period, "label": label, "days": days}
    )
    self.balance = self.balance + income
    print("Income was added to balance")
    print(f"Balance: {self.balance}")
    print()
```

| Line | Explanation |
|------|-------------|
| `def income1(self, income, period, label):` | Stores one income. `income` is the amount, `period` is `"day"`, `"week"`, `"month"` or `"year"`, and `label` is extra info (month name, year, or empty). |
| `days = DAYS[period]` | Looks up how many days this period covers (1, 7, 30 or 365). |
| `self.income_list.append(` ... `)` | Adds a new entry to the end of the income list. |
| `{"amount": income, "period": period, "label": label, "days": days}` | The entry itself: a dictionary holding all four pieces of information. |
| `self.balance = self.balance + income` | Increases the balance by the income. |
| `print("Income was added to balance")` | Confirmation message. |
| `print(f"Balance: {self.balance}")` | Prints the new balance. The `f` before the string lets `{self.balance}` be replaced by its value. |
| `print()` | Prints an empty line for readability. |

---

### 2.5 `range_day`: show income for a day

```python
def range_day(self, income):
    print(f"Income for the day: {income:.2f}")
```

| Line | Explanation |
|------|-------------|
| `def range_day(self, income):` | Report method for a one-day income. |
| `print(f"Income for the day: {income:.2f}")` | Prints the income. `:.2f` formats the number with exactly 2 decimal places. A day is already one day, so no division is needed. |

---

### 2.6 `range_week`: show the daily average for a week

```python
def range_week(self, income):
    week_average = income / 7
    print(f"Daily average income for this week: {week_average:.2f}")
```

| Line | Explanation |
|------|-------------|
| `def range_week(self, income):` | Report method for a weekly income. |
| `week_average = income / 7` | Divides the weekly income by 7 days to get the average per day. |
| `print(...)` | Prints that average with 2 decimal places. |

---

### 2.7 `range_month`: show the daily average for a month

```python
def range_month(self, income, name):
    month_average = income / 30
    print(f"Daily average income for {name}: {month_average:.2f}")
```

| Line | Explanation |
|------|-------------|
| `def range_month(self, income, name):` | `name` is the month label the user typed. |
| `month_average = income / 30` | Divides by 30, a fixed approximation of a month's length. |
| `print(...)` | Prints the average, mentioning the month name. |

---

### 2.8 `range_year`: show the daily average for a year

```python
def range_year(self, income, year):
    year_average = income / 365
    print(f"Daily average income for {year}: {year_average:.2f}")
```

| Line | Explanation |
|------|-------------|
| `def range_year(self, income, year):` | `year` is the year label. |
| `year_average = income / 365` | Divides by 365 (it ignores leap years). |
| `print(...)` | Prints the daily average for that year. |

---

### 2.9 `add_income_menu`: the "Add Income" screen

```python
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
```

| Line | Explanation |
|------|-------------|
| `def add_income_menu(self):` | Handles the whole "add income" flow. |
| `inc = self.ask_number("Enter income: ")` | Asks for the amount, which must be a number greater than 0 (see `ask_number`). |
| *(blank line)* | Visual separation only. |
| `while True:` | Loop to ask for the period until it is valid. |
| `long = input(...).lower().strip()` | Reads the period, lowercased and trimmed. The variable is named `long` (meaning "length of the period"). |
| `if long in ("day", "week", "month", "year"):` | Checks that the answer is one of the four allowed values. |
| `break` | Valid answer, so leave the loop. |
| `print("Please type day, week, month or year")` | Reached only for invalid input; the loop repeats. |
| `label = ""` | Starts with an empty label. Day and week incomes don't need one. |
| `if long == "month":` | For monthly income, a label is required. |
| `while label == "":` | Keeps asking until the user types something non-empty. |
| `label = input("Which month? ").strip()` | Reads the month name and trims spaces. (Any text is accepted, not just real month names.) |
| `elif long == "year":` | For yearly income, the label is the year. |
| `label = str(self.ask_year())` | Calls `ask_year()` to get the year number, then converts it to a string so all labels have the same type. |
| `self.income1(inc, long, label)` | Saves the entry and updates the balance. |
| `if long == "day":` | Chooses which summary to print. |
| `self.range_day(inc)` | Day summary. |
| `elif long == "week":` / `self.range_week(inc)` | Week summary. |
| `elif long == "month":` / `self.range_month(inc, label)` | Month summary, with the month name. |
| `else:` / `self.range_year(inc, label)` | The only remaining option is `"year"`, so print the year summary. |
| `print()` | Blank line after the output. |

---

### 2.10 `outcome1`: record a spending entry

```python
def outcome1(self, outcome, comment):
    self.outcome_list.append({"amount": outcome, "comment": comment})
    self.balance = self.balance - outcome
    print("Outcome was taken from balance")
    print(f"Balance: {self.balance}")
    print()
```

| Line | Explanation |
|------|-------------|
| `def outcome1(self, outcome, comment):` | Stores one spending entry. `outcome` is the amount and `comment` describes what it was for. |
| `self.outcome_list.append({...})` | Adds a dictionary with the amount and comment to the spending list. |
| `self.balance = self.balance - outcome` | Subtracts the spending from the balance. |
| `print("Outcome was taken from balance")` | Confirmation message. |
| `print(f"Balance: {self.balance}")` | Prints the new balance. |
| `print()` | Blank line. |

---

### 2.11 `add_outcome_menu`: the "Add Outcome" screen

```python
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
```

| Line | Explanation |
|------|-------------|
| `def add_outcome_menu(self):` | Handles the whole "add spending" flow. |
| `out = self.ask_number("Enter outcome: ")` | Asks for the amount to spend (must be greater than 0). |
| `if out > self.balance:` | Checks whether the spending is more than the money available. |
| `print(f"Insufficient funds! Balance: {self.balance}.")` | Warns the user and shows the current balance. |
| `print()` | Blank line. |
| `return` | Leaves the method early, so nothing is recorded. |
| `comment = input("What was the money spent on? ").strip()` | Asks for a description and trims spaces. |
| `if comment == "":` | If the user just pressed Enter... |
| `comment = "No comment"` | ...use a default text instead of an empty string. |
| `self.outcome1(out, comment)` | Saves the spending and reduces the balance. |

---

### 2.12 `show_finance`: the "Show Balance" report

```python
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
```

| Line | Explanation |
|------|-------------|
| `def show_finance(self):` | Prints a full summary. |
| `total_income = sum(item["amount"] for item in self.income_list)` | Goes through every income entry, takes its `"amount"`, and adds them all up. |
| `total_outcome = sum(...)` | Same, for all spending entries. |
| `total_days = sum(item["days"] for item in self.income_list)` | Adds up the number of days covered by all income entries (for example, one week and one month give 37). |
| `if total_days > 0:` | Guards against division by zero when no income has been added yet. |
| `average = total_income / total_days` | Average income per day across all entries. |
| `else:` / `average = 0` | If there are no income entries, the average is simply 0. |
| `print("==== MONITORING ====")` | Header line. |
| `print(f"Balance: {self.balance}")` | Current balance. |
| `print(f"Total income: {total_income}")` | Sum of all income. |
| `print(f"Total outcome: {total_outcome}")` | Sum of all spending. |
| `print(f"Average daily income (all entries): {average:.2f}")` | Average per day, 2 decimals. |
| `print()` | Blank line. |
| `if self.income_list:` | An empty list counts as `False`, so this section only prints if there is at least one income. |
| `print("Income history:")` | Section title. |
| `for item in self.income_list:` | Loops through each stored income. |
| `text = item["period"]` | Starts with the period name (`day`, `week`, ...). |
| `if item["label"] != "":` | If there is a label (month name or year)... |
| `text = text + " " + item["label"]` | ...append it, for example `month March` or `year 2026`. |
| `print(f"- {item['amount']}: {text}")` | Prints one line per income, like `- 500.0: month March`. Single quotes inside the f-string avoid clashing with the outer double quotes. |
| `print()` | Blank line after the list. |
| `if self.outcome_list:` | Only print spending history if there is any. |
| `print("Spending history:")` | Section title. |
| `for item in self.outcome_list:` | Loop through each spending entry. |
| `print(f"- {item['amount']}: {item['comment']}")` | Prints each as `- 20.0: coffee`. |
| `print()` | Blank line. |

---

### 2.13 `choice`: the main menu loop

```python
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
```

| Line | Explanation |
|------|-------------|
| `def choice(self):` | The main loop of the program. It shows the menu and runs the chosen action. |
| `while True:` | Repeats the menu until the user chooses Exit. |
| `print("1. Add Income")` ... `print("0. Exit")` | Print the four menu options. |
| `try:` | Starts a block where an error may occur. |
| `c = int(input("Choose option 0-3: "))` | Reads the choice and converts it to an integer. |
| `except ValueError:` | Runs if the input was not a whole number (for example `abc` or empty). |
| `print("Please enter a number (0-3)")` | Error message. |
| `print()` | Blank line. |
| `continue` | Goes back to the top of the loop and shows the menu again. |
| `print()` | Blank line after a valid number, for cleaner output. |
| `if c == 1:` / `self.add_income_menu()` | Option 1 starts the add-income flow. |
| `elif c == 2:` / `self.add_outcome_menu()` | Option 2 starts the add-spending flow. |
| `elif c == 3:` / `self.show_finance()` | Option 3 shows the report. |
| `elif c == 0:` | Option 0 means exit. |
| `print("Goodbye!")` | Farewell message. |
| `break` | Ends the `while` loop, so the method finishes and the program ends. |
| `else:` | Any other number (like 7 or -1). |
| `print("Only 4 options (0-3)")` | Tells the user the valid range. |
| `print()` | Blank line. |

---

## 3. The program entry point

```python
if __name__ == "__main__":
    Monitoring().choice()
```

| Line | Explanation |
|------|-------------|
| `if __name__ == "__main__":` | True only when the file is run directly (`python file.py`), and False when it is imported into another file. This prevents the program from starting automatically on import. |
| `Monitoring().choice()` | Creates a new `Monitoring` object with default values (year 2026, balance 0) and immediately starts its menu loop. |

---

## 4. How it all fits together

1. The program starts at the `if __name__ == "__main__":` line and creates a `Monitoring` object.
2. `choice()` shows the menu in a loop.
3. **Option 1** calls `add_income_menu()`, which uses `ask_number()`, possibly `ask_year()`, then `income1()` and one of the `range_*()` methods.
4. **Option 2** calls `add_outcome_menu()`, which uses `ask_number()`, checks the balance, then calls `outcome1()`.
5. **Option 3** calls `show_finance()` to print the totals and history.
6. **Option 0** ends the loop and the program.

## 5. Known limitations (still present in this version)

- `ask_number()` and `ask_year()` crash with `ValueError` on non-numeric input.
- `ask_number()` does not reject `nan`.
- Month names are not validated.
- `range_*` methods use hard-coded 7, 30 and 365 instead of the `DAYS` constant.
- The default year `2026` is hard-coded.
- Money uses floats, which can produce tiny rounding artifacts.
- Data is not saved to disk.