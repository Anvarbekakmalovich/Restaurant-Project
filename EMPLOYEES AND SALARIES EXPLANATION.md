# Employees and Salaries: Code Explanation

This document explains the `Employees` program function by function and line by line. For each function you will find the commented code first, then a short summary of what the function does.

---

## Overview

The program is a small console application that manages a list of employees. It lets you:

- **Show** all employees with their ID, name, department and salary
- **Hire** a new employee
- **Edit** an existing employee
- **Fire** (delete) an employee

All data is stored in memory, in a dictionary. When the program stops, the data is lost.

**Structure of the data:**

```python
{
    101: {"name": "Ali", "department": "IT", "salary": 5000},
    102: {"name": "Vera", "department": "HR", "salary": 4000},
}
```

The key is the employee ID. The value is another dictionary with the employee's details.

---

## The class: `Employees`

```python
class Employees:                              # Defines a class named Employees; it groups all the data and functions for managing employees
```

A class is a blueprint. Everything below (the data and the functions) belongs to `Employees`.

---

## 1. `__init__(self)`: the constructor

Runs automatically once, when an `Employees` object is created. It prepares the starting data.

```python
    def __init__(self):                       # Constructor: runs automatically when Employees() is created
        self.employees = {                    # Creates a dictionary that stores all employees (key = ID, value = employee details)

        }                                     # The dictionary is empty at the start, so there are no employees yet
        self.next_id = 101                    # The ID that will be given to the next hired employee; starts at 101
```

| Line | What it does |
|---|---|
| `def __init__(self):` | Declares the constructor. `self` refers to the object being created. |
| `self.employees = {}` | Creates the empty dictionary that holds all employees. |
| `self.next_id = 101` | Stores the next free ID. It is increased by 1 after each hire, so IDs are never reused. |

---

## 2. `show(self)`: display all employees

Prints a formatted table of every employee.

```python
    def show(self):                           # Function that prints the list of employees
        print("==== EMPLOYEES AND SALARIES ====")   # Prints the title of the list
        print("-" * 40)                       # Prints a line of 40 dashes as a separator
        if not self.employees:                # Checks whether the dictionary is empty
            print("No employees yet.")        # Tells the user that there is nobody in the list
            print("-" * 40)                   # Prints a closing separator line
        for emp_id, data in self.employees.items():   # Loops over every employee: emp_id is the key, data is the details dictionary
            print(f"ID: {emp_id} | Name: {data['name']} | Department: {data['department']} | Salary: {data['salary']:,}")   # Prints one employee on one line; :, adds thousands separators (5000 -> 5,000)
            print("-" * 40)                   # Prints a separator line after each employee
```

| Line | What it does |
|---|---|
| `print("==== EMPLOYEES AND SALARIES ====")` | Prints the heading. |
| `print("-" * 40)` | Repeats `-` 40 times to draw a divider. |
| `if not self.employees:` | True when the dictionary is empty (an empty dictionary counts as `False`). |
| `print("No employees yet.")` | Message shown only when the list is empty. |
| `for emp_id, data in self.employees.items():` | Goes through each key/value pair. If the dictionary is empty, the loop body does not run. |
| `print(f"ID: ...")` | Prints the employee's details using an f-string. `{data['salary']:,}` formats the salary with commas. |

---

## 3. `ask_text(self, text)`: read a non-empty text value

A helper function used to ask for text (name, department) and refuse empty answers.

```python
    def ask_text(self, text):                 # Helper: asks the user for text; "text" is the question shown on screen
        value = input(text).strip()           # Shows the question, reads the answer, and removes spaces at the start and end
        while value == "":                    # Repeats as long as the answer is empty
            print("This cannot be empty.")    # Explains the problem to the user
            value = input(text).strip()       # Asks the same question again
        return value                          # Gives the valid (non-empty) text back to the caller
```

| Line | What it does |
|---|---|
| `value = input(text).strip()` | `input()` reads what the user types. `.strip()` removes leading and trailing whitespace, so `"   "` becomes `""`. |
| `while value == "":` | Keeps asking until something is typed. |
| `return value` | Sends the valid answer back to the function that called `ask_text`. |

---

## 4. `ask_number(self, text)`: read a positive whole number

A helper function used for the salary. It accepts only whole numbers greater than 0.

```python
    def ask_number(self, text):               # Helper: asks the user for a number; "text" is the question shown on screen
        value = input(text).strip()           # Reads the answer as text and removes surrounding spaces
        while not (value.isdigit() and int(value) > 0):   # Repeats while the answer is NOT (only digits AND greater than 0)
            print("Please enter a number greater than 0.")   # Tells the user what is expected
            value = input(text).strip()       # Asks the question again
        return int(value)                     # Converts the valid text into an integer and returns it
```

| Line | What it does |
|---|---|
| `value.isdigit()` | True only if every character is a digit. This rejects letters, negative signs and decimals like `12.5`. |
| `int(value) > 0` | Rejects `0`. Because of `and`, this runs only when `isdigit()` is true, so `int()` never crashes. |
| `while not (...)` | Loops until both conditions are true. |
| `return int(value)` | Returns a real number (type `int`), not text. |

---

## 5. `ask_id(self)`: read and validate an employee ID

Asks for an ID and checks that the employee exists. Returns the ID, or `None` if the user cancels or the ID is wrong.

```python
    def ask_id(self):                         # Helper: asks for an employee ID and checks that it exists
        value = input("Enter employee ID (0 to cancel): ").strip()   # Reads the ID as text; 0 means cancel
        if value.isdigit() and int(value) in self.employees:         # Checks: only digits AND this ID exists in the dictionary
            return int(value)                 # Valid ID: converts it to an integer and returns it
        if value != "0":                      # Reaches here when the ID is invalid; if the user did not type 0 ...
            print("There is no employee with this ID.")              # ... tells them that the ID was not found
        return None                           # Returns None to signal "no employee selected" (cancelled or invalid)
```

| Line | What it does |
|---|---|
| `value.isdigit() and int(value) in self.employees` | First makes sure the input is a number, then checks that it is a key of the dictionary. |
| `return int(value)` | Returns the valid ID as an integer. |
| `if value != "0":` | Prints the error only for a wrong ID. If the user typed `0` (cancel), nothing is printed. |
| `return None` | `None` means "nothing selected". `edit` and `fire` check for it and stop. |

---

## 6. `hire(self)`: add a new employee

Collects the employee's details and stores them in the dictionary.

```python
    def hire(self):                           # Function that adds a new employee
        name = self.ask_text("Enter new employee's full name: ")          # Asks for the name (cannot be empty)
        department = self.ask_text("Enter new employee's department: ")   # Asks for the department (cannot be empty)
        salary = self.ask_number("Enter new employee's salary: ")         # Asks for the salary (must be a number greater than 0)
        self.employees[self.next_id] = {"name": name, "department": department, "salary": salary}   # Saves the employee under the next free ID
        print(f"New employee {name} is hired. ID: {self.next_id}")        # Confirms the hire and shows the assigned ID
        self.next_id += 1                     # Increases the counter so the next employee gets a new, unused ID
```

| Line | What it does |
|---|---|
| `name = self.ask_text(...)` | Uses the helper to read a valid name. |
| `department = self.ask_text(...)` | Uses the helper to read a valid department. |
| `salary = self.ask_number(...)` | Uses the helper to read a valid salary. |
| `self.employees[self.next_id] = {...}` | Creates a new dictionary entry. The key is the new ID and the value holds the details. |
| `print(f"New employee ...")` | Confirmation message that includes the new ID. |
| `self.next_id += 1` | Shortcut for `self.next_id = self.next_id + 1`. It is done last so the message above shows the ID that was just used. |

---

## 7. `edit(self)`: change an employee's details

Lets the user update the name, department and salary. Pressing Enter keeps the old value.

```python
    def edit(self):                           # Function that changes an existing employee
        emp_id = self.ask_id()                # Asks which employee to edit and validates the ID
        if emp_id is None:                    # If the user cancelled or the ID was invalid ...
            return                            # ... leave the function and go back to the menu
        data = self.employees[emp_id]         # Gets the employee's dictionary; changing "data" changes the stored employee
        print("Press Enter to keep the old value.")   # Tells the user how to skip a field
        name = input(f"Name [{data['name']}]: ").strip()                 # Shows the current name in brackets and reads the new one
        department = input(f"Department [{data['department']}]: ").strip()   # Shows the current department and reads the new one
        salary = input(f"Salary [{data['salary']:,}]: ").strip()         # Shows the current salary (with commas) and reads the new one
        if name != "":                        # If the user typed something for the name ...
            data["name"] = name               # ... replace the old name
        if department != "":                  # If the user typed something for the department ...
            data["department"] = department   # ... replace the old department
        if salary.isdigit() and int(salary) > 0:   # If the salary is a valid number greater than 0 ...
            data["salary"] = int(salary)      # ... convert it to an integer and replace the old salary
        elif salary != "":                    # Otherwise, if something was typed but it was not valid ...
            print("Salary was not changed: it must be a number greater than 0.")   # ... explain why the salary was not changed
        print(f"Employee {emp_id} is updated.")   # Confirms that the edit is finished
```

| Line | What it does |
|---|---|
| `emp_id = self.ask_id()` | Gets a valid ID or `None`. |
| `if emp_id is None: return` | Stops the function early when there is nothing to edit. |
| `data = self.employees[emp_id]` | Does not copy the dictionary. It points to the same one, so changes are saved automatically. |
| `input(f"Name [{data['name']}]: ")` | The text in brackets is the current value, which is a hint for the user. |
| `if name != "":` | An empty answer means "keep the old value", so nothing is changed. |
| `if salary.isdigit() and int(salary) > 0:` | Same validation as in `ask_number`. |
| `elif salary != "":` | Runs only when the salary is not valid and not empty, so the user sees a warning. If it is empty, the old salary is silently kept. |
| `print(f"Employee {emp_id} is updated.")` | Final message. It is also printed when nothing was actually changed. |

---

## 8. `fire(self)`: remove an employee

Asks for confirmation and then deletes the employee.

```python
    def fire(self):                           # Function that removes an employee
        emp_id = self.ask_id()                # Asks which employee to fire and validates the ID
        if emp_id is None:                    # If the user cancelled or the ID was invalid ...
            return                            # ... leave the function and go back to the menu
        name = self.employees[emp_id]["name"]     # Saves the name first, because it is needed for messages (and the data will be deleted)
        answer = input(f"Fire {name}? (yes/no): ").strip().lower()   # Asks for confirmation; .lower() makes "YES" and "Yes" work too
        if answer == "yes":                   # Only the exact answer "yes" confirms the action
            del self.employees[emp_id]        # Deletes the employee from the dictionary
            print(f"{name} is fired.")        # Confirms that the employee was removed
        else:                                 # Any other answer (including "no") ...
            print("Cancelled.")               # ... cancels the action and nothing is deleted
```

| Line | What it does |
|---|---|
| `name = self.employees[emp_id]["name"]` | Reads the name before deleting, so it can be shown in the messages. |
| `.strip().lower()` | Removes spaces and converts to lowercase, so the comparison is not case-sensitive. |
| `del self.employees[emp_id]` | Removes the key and its value from the dictionary. The ID is not reused later, because `next_id` only increases. |
| `else: print("Cancelled.")` | Protects against accidental deletion. |

---

## 9. `run(self)`: the main menu loop

Controls the whole program. It repeats until the user chooses `0`.

```python
    def run(self):                            # Main function: shows the menu again and again until the user exits
        while True:                           # Infinite loop; it is stopped only by "break" below
            self.show()                       # Prints the current list of employees before every menu
            print("1. Hire Employee")         # Menu option 1
            print("2. Edit Employee")         # Menu option 2
            print("3. Fire Employee")         # Menu option 3
            print("0. Back")                  # Menu option 0: leave the menu
            choice = input("Enter command (0-3): ").strip()   # Reads the user's choice as text
            if choice == "1":                 # If the user chose 1 ...
                self.hire()                   # ... run the hire function
            elif choice == "2":               # Otherwise, if the user chose 2 ...
                self.edit()                   # ... run the edit function
            elif choice == "3":               # Otherwise, if the user chose 3 ...
                self.fire()                   # ... run the fire function
            elif choice == "0":               # Otherwise, if the user chose 0 ...
                break                         # ... stop the loop, which ends the function and the program
            else:                             # Anything else is invalid ...
                print("There are 4 options only!")   # ... tell the user (the options are 0, 1, 2 and 3)
```

| Line | What it does |
|---|---|
| `while True:` | Starts a loop that never ends by itself. |
| `self.show()` | Refreshes the list on screen, so every change is visible at once. |
| `choice = input(...).strip()` | The choice is kept as text, so letters such as `abc` do not crash the program. |
| `if / elif / elif / elif / else` | Picks exactly one action depending on the choice. |
| `break` | Exits the `while` loop, so `run` finishes. |

---

## 10. Starting the program

```python
Employees().run()                             # Creates an Employees object (calls __init__) and immediately starts its menu with run()
```

- `Employees()` creates the object and runs `__init__`, giving an empty employee list and `next_id = 101`.
- `.run()` starts the menu loop.
- The object is not stored in a variable, because it is not needed anywhere else.

---

## Program flow summary

```
Start
  |
  v
Employees()  -->  __init__ : empty dictionary, next_id = 101
  |
  v
run()  -->  show() list  -->  print menu  -->  read choice
                                                  |
                  +----------+----------+---------+---------+
                  |          |          |         |         |
                 "1"        "2"        "3"       "0"      other
                hire()     edit()     fire()    break     error
                  |          |          |                    |
                  +----------+----------+--------------------+
                                   |
                         back to the top of the loop
```

## Helper functions at a glance

| Function | Used by | Returns |
|---|---|---|
| `ask_text(text)` | `hire` | A non-empty string |
| `ask_number(text)` | `hire` | An integer greater than 0 |
| `ask_id()` | `edit`, `fire` | A valid employee ID (int), or `None` |

## Notes

- **Data is not saved.** Everything is kept in memory and disappears when the program closes. To keep it, you could save the dictionary to a JSON file.
- **Salary is a whole number.** `isdigit()` rejects decimals such as `1500.50`.
- **IDs are never reused.** After firing employee 101, the next hire still gets the next number, not 101.
- **The "Back" option exits the program.** `0` only leaves `run()`. Because `Employees().run()` is the last line of the file, the program ends. It would return to a previous menu only if this class were called from a larger program.
