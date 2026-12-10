# Khanate Restaurant Management System

## Team Members

| Full name | Student ID |
|---|---|
| Anvarbek Akrombekov | B0610053 | IT 26-03
| Aliakbar Karimov | B0610074 | IT 26-03
| Ulug'bek Ozodov | B0610011 | IT 26-01
| Avazbek Xolmurodov | B0610080 | IT 26-03

## Problem and Description

Running a restaurant means keeping track of many things at once: staff and salaries, the menu, customer feedback, problems in the building, money coming in and going out, and debts. When all of this is on paper or in separate files, information gets lost and mistakes happen.

**Khanate Restaurant Management System** is a console program written in Python for the fictional restaurant "Khanate". It puts six management tools in one menu, so the owner or manager can see and change everything in one place. The program checks every input (empty text, wrong numbers, invalid dates, yes/no answers), so wrong input does not crash it.

## How to Build and Run

Python programs do not need to be compiled.

**Requirements**
- Python 3.8 or newer
- A terminal that can show Unicode characters and emoji (box lines and icons are used in the menus)

**Steps**
1. Download or clone the project and save the code file as `khanate.py`.
2. Open a terminal in the project folder.
3. Run:
   ```bash
   python khanate.py
   ```
   On some systems use `python3 khanate.py`.
4. Type the number of a menu option and press Enter. Enter `0` to go back or to exit.

## Main Features

| Menu | Section | What it does |
|---|---|---|
| 1 | **Employees and salaries** | Shows all 38 employees with ID, profession, department and salary. Hire, edit (press Enter to keep an old value) and fire employees, with a yes/no confirmation before firing. |
| 2 | **Meals** | Shows the menu by category (Seafood, Pasta, Steak) with prices. Add, edit and remove meals. Meal keys are made automatically and never repeat. |
| 3 | **Customer reviews** | Shows reviews with rating, date and comment (long comments are wrapped). The manager can respond to a review, replace an old response, and see all responses. |
| 4 | **Weaknesses** | A list of the restaurant's problems. Mark one or all problems as solved and write the solution. Add new weaknesses (duplicates are rejected). The history of solved problems shows each problem with its solution. |
| 5 | **Monitoring (finances)** | Add income for a day, week, month or year (leap years are handled). Add expenses with a comment; an expense cannot be bigger than the balance. Shows balance, total income, total expenses, net income and average daily income. |
| 6 | **Debts** | Add a debt with a date (dates in the future are rejected) and a comment. Pay a debt fully or partly and see the percent paid and the amount left. Shows the total debt and the debt history. |

**Other details**
- Every section is a separate class with its own `run()` menu.
- Input is validated everywhere, and long operations can be cancelled with `0`.
- Data is stored in memory while the program runs. It is not saved to a file when you exit.

## Screenshots



**Main menu**
<img width="437" height="323" alt="image" src="https://github.com/user-attachments/assets/cd4bb574-640a-4ec8-9c9f-89d3a02987b2" />


**Employees and salaries**

![Employees](screenshots/employees.png)

**Meals**

![Meals](screenshots/meals.png)

**Customer reviews**

![Reviews](screenshots/reviews.png)

**Weaknesses and history**

![Weaknesses](screenshots/weaknesses.png)

**Monitoring (finances)**

![Monitoring](screenshots/monitoring.png)

**Debts**

![Debts](screenshots/debts.png)
