Khanate Restaurant Manager - code comments

File: Khanate_Restaurant.py
A console program in pure Python. The user types numbers in text menus.
Each of the 6 sections is a class with a run() method that shows its own menu.
All data is kept in memory only. When the program closes, all changes are lost.
The sections do not affect each other.


GENERAL

How the program works:
The program creates the 6 objects once at the start. Then the main menu repeats until the user chooses 0. Choosing a number calls the run() method of that section. Choosing 0 inside a section goes back to the main menu. Because the objects are created only once, data stays while the program is open.

Things used in many places:
- run(): the menu loop of a section. It repeats until the user chooses 0.
- isdecimal(): checks that the input has only digits. It rejects letters, minus signs, decimals and symbols.
- try/except ValueError around int(input()): if the user types letters, it prints an error and asks again instead of crashing.
- while True loops: a question repeats until the answer is valid.
- Entering 0 usually cancels the current action.
- Dangerous actions (fire, remove, replace, clear) ask yes or no first.


MAIN MENU

Main_menu(): only prints the menu. It has no logic.

Bottom of the file (if __name__ == "__main__"): runs only when this file is started directly. It creates the 6 objects and loops: show menu, read a number, call the matching run(). A letter gives an error (ValueError). A number outside 0-6 gives an error from the final else. Option 0 prints goodbye and stops the program.


EMPLOYEES (class Employees)

Job: staff and salaries.

Data: self.employees is a dictionary: ID -> name, profession, department, salary. It starts with 38 employees, IDs 101 to 138. self.next_id (139) is the ID for the next hired employee. IDs are never reused, even after firing.

show(): prints all employees, one line each. Runs every time the Employees menu is shown, so the list is always up to date.
ask_text(): asks for text and repeats if it is empty. Used by hire().
ask_number(): asks for a salary and repeats until it is a number greater than 0. Used by hire().
ask_id(): asks for an employee ID and repeats until the ID exists. Entering 0 returns None, which means cancel. Used by edit() and fire().
hire() (option 1): asks name, profession, department and salary, saves the new employee under next_id, then increases next_id by 1.
edit() (option 2): asks for the ID, then each field. Pressing Enter keeps the old value. The salary question repeats until it is empty or a valid number. Changes are applied after all questions are answered.
fire() (option 3): asks for the ID, then yes or no. Yes deletes the employee.
run(): the Employees menu loop (1 hire, 2 edit, 3 fire, 0 back).


MEALS (class Meals)

Job: the menu and prices.

Data: self.menu is a dictionary: category -> key -> name and price. There are 3 categories (Дары моря 5 dishes, Паста 4 dishes, Стейк 15 dishes), 24 dishes in total. The key is an internal short name. The user never types it.

get_items(): turns the menu into one flat list. This gives each dish its number from 1 to 24.
show_list(): prints the menu with numbers. Runs when entering Meals and on option 4.
read_price(): reads a price and returns a positive whole number, or None if invalid. Used by add_meal().
ask_number(): asks for a dish number. Repeats until the input is a number within the range. 0 means cancel. Used by edit_meal() and remove_meal().
make_key(): makes a unique key from the dish name. If the key already exists, it adds _2, _3 and so on. This way a new dish never overwrites an old one.
add_meal() (option 2): asks for category (0 cancels), name (not empty) and price (positive whole number), then saves the dish.
edit_meal() (option 1): asks for the dish number, then a new name and a new price. Enter keeps the old value. The price question repeats until it is empty or valid.
remove_meal() (option 3): asks for the dish number, then yes or no. Yes removes the dish.
run(): shows the menu once, then the Meals menu loop (1 edit, 2 add, 3 remove, 4 show, 0 back).

Note: dish numbers are positions. After adding or removing a dish the numbers shift, so show the menu again before choosing a number.


CUSTOMER REVIEWS (class ReviewList)

Job: guest reviews and our replies.

Data: self.reviews is a list of 6 reviews. Each has author, rating, date, comment and response. An empty author is shown as Anonymous. An empty response means we have not replied. The date is plain text and the rating is not checked. They are only displayed.

show_reviews(): prints all reviews with number, author, rating, date, comment and the response if there is one. It wraps long comments to 46 characters per line. Runs on option 1 and at the start of respond_menu().
respond_menu() (option 2): shows the reviews and asks for a number (0 exits). If the review already has a response, it asks whether to replace it. Then it asks for the response text (cannot be empty) and saves it. After one reply it returns to the Reviews menu.
show_responses() (option 3): prints only the reviews that have a response. It says No responses yet if there are none.
run(): the Reviews menu loop (1 show, 2 respond, 3 show responses, 0 back).

Note: the word wrap code is written twice (show_reviews and show_responses). To change the width 46, change it in both places.


WEAKNESSES (class Weaknesses)

Job: problems of the restaurant and how they were solved.

Data: self.problems is a list of 10 unsolved problems. self.history is a list of pairs (problem, solution) for solved problems. Solving a problem moves it from problems to history.

ask_solution(): asks how the problem was solved and repeats if empty. Entering 0 returns an empty text, which the caller treats as stop or cancel.
show(): prints the numbered list of problems. Runs at the top of every menu loop so the list is always current.
show_history(): prints solved problems with their solutions (option 4).
solve_all() (option 1): asks yes or no, then goes through the problems in order and asks a solution for each. Entering 0 stops. Problems already answered are saved, the rest stay in the list.
solve_one() (option 2): asks for a problem number (0 exits), asks if it is solved, then asks for the solution. It adds the pair to history and removes the problem from the list. It repeats until the user enters 0 or the list is empty.
add() (option 3): asks for a new weakness. It repeats if the text is empty or already on the list (case is ignored). Entering 0 cancels.
run(): the Weaknesses menu loop (1 solve all, 2 solve one, 3 add, 4 history, 0 back).


MONITORING (constants and class Monitoring)

Job: income, expenses and balance.

Constants:
DAYS: default number of days for day, week, month, year.
MONTHS: real number of days of each month (February is 28). It is also used by the Debts class, so keep it at module level.

Data: self.balance (starts at 0), self.year (2026, written in the code), self.income_list and self.outcome_list.

ask_number(): reads a positive whole number. Used for the income amount.
ask_year(): used only when the income is for a year. Yes means the current year. No asks for a year from 2000 to the current year.
income1(): saves the income, adds it to the balance, prints the balance.
outcome1(): saves the expense, subtracts it from the balance, prints the balance.
range_day, range_week, range_month, range_year: print the daily average of the income. This is the income divided by the number of days of the period.
add_income_menu() (option 1): asks the amount, then day, week, month or year. For a month it asks the month name and uses its real number of days (29 for February in a leap year). For a year it uses 366 days in a leap year. Then it saves the income and prints the daily average.
add_outcome_menu() (option 2): refuses immediately if the balance is 0 or less. Otherwise it asks for the amount (0 cancels) and repeats if the amount is more than the balance. Then it asks for a comment (an empty comment becomes No comment) and saves the expense.
show_finance() (option 3): prints the balance, total income, total expenses, net income (income minus expenses) and the average daily income (total income divided by the total days of all income entries). Then it prints the income history and the expense history.
run(): the Monitoring menu loop (1 add income, 2 add expense, 3 show balance, 0 back).

Note: the balance starts at 0, so income must be added before an expense.


DEBTS (class Debts)

Job: money the restaurant owes.

Data: self.debts_list is a list of debts. Each has amount, day, month, year and comment. __init__ sets year=2026, today=18, month="November".

Important: today is written in the code as 18 November 2026. Answering yes to "Was the debt taken today?" always saves this date, and the check for future dates uses it too. Change these values, or read the real date with datetime, when you continue the project.

ask_number(): reads a positive whole number for the amount.
ask_month(): asks for a month name and checks it against MONTHS.
ask_day(): asks for a day between 1 and the maximum for that month.
add_debt() (option 1): asks the amount and an optional comment, then asks if the debt was taken today. Yes uses the date written in the code. No asks the year (2000 to the current year), the month and the day. February has 29 days only if the debt year is a leap year. If the year is the current year, the date cannot be after today, otherwise it asks the month and day again. Then it saves the debt and prints all debts.
pay_debt() (option 2): does nothing if there are no debts. It asks if all debts are paid (yes clears the whole list). Otherwise it shows the debts and asks which number was paid (0 cancels). Then it asks if it was paid fully. Yes removes the debt. No asks the amount paid, which cannot be more than the debt. The amount is subtracted, and the program prints the percent paid and the amount remaining. When the amount reaches 0 the debt is removed.
show_debts() (option 3): prints the total of all debts and each debt with date and comment. It is also called inside pay_debt() so the user can choose a number.
run(): the Debts menu loop (1 add, 2 pay, 3 show, 0 back).

Note: the percent printed after a partial payment is calculated from the remaining debt, not from the original amount. Example: a debt of 300,000, pay 100,000 gives 33.33 percent. Then paying 100,000 of the remaining 200,000 gives 50.00 percent.


KNOWN LIMITS AND IDEAS

- Data is not saved. It could be saved to a file with the json module.
- The date and year are written in the code. They could be read with datetime.
- Debts, expenses and the balance are not connected.
- Review rating and date are not checked.
- Some code is repeated: word wrap (2 times), leap year check (4 times), ask_number (3 classes). It could be moved into helper functions.


WHERE TO CHANGE THINGS

- Starting employees: Employees.__init__
- Starting dishes: Meals.__init__
- Starting reviews: ReviewList.__init__
- Starting problems: Weaknesses.__init__
- Review line width: the number 46 in show_reviews and show_responses
- Today's date and year: Debts.__init__ and Monitoring.__init__
- How a menu looks: the print lines in the run() method of that class
- A new main menu section: write a class with run(), add it to Main_menu() and to the if/elif list at the bottom of the file
