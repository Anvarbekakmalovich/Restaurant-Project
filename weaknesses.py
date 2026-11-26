class Weaknesses:
    def __init__(self):
        self.problems = [
            "2 chairs were broken",
            "Small menu size",
            "High prices",
            "unattractive design",
            "lack of space for children playground in the ground floor",
            "wrong positioning of buildings",
        ]

    def show(self):
        if not self.problems:
            print("No Problems found")
            print()
        else:
            print("--- WEAKNESSES ---")
            for i, problem in enumerate(self.problems, start=1):
                print(f"{i}. {problem}")
            print("-" * 28)
            print()

    def solve_all(self):
        if not self.problems:
            print("No problems found")
            print()
            return
        while True:
            answer = input("Mark all problems as solved? (yes/no): ").strip().lower()
            if answer == "yes":
                self.problems.clear()
                print("All problems are solved")
                print()
                break
            elif answer == "no":
                print("Problems are not deleted.")
                print()
                break
            else:
                print("Please enter only YES or NO")

    def solve_one(self):
        if not self.problems:
            print("No problems found")
            print()
            return
        while True:
            try:
                number = int(input("Which problem is solved? (0 to exit): "))
            except ValueError:
                print("Please enter only number")
                continue
            if number == 0:
                break
            elif 1 <= number <= len(self.problems):
                self.problems.pop(number - 1)
                print("Problem is solved")
                print()
                break
            else:
                print("Problem is not found")

    def add(self):
        while True:
            text = input("Enter new weakness: ").strip()
            if text == "":
                print("Please enter a weakness")
                print()
                continue
            self.problems.append(text)
            print("Weakness added")
            print()
            break

    def run(self):
        while True:
            self.show()
            print("1 Mark all problems as solved")
            print("2 Mark a problem as solved")
            print("3 Add a weakness")
            print("0 Back")
            choice = input("Choose: ").strip()

            if choice == "1":
                self.solve_all()
            elif choice == "2":
                self.solve_one()
            elif choice == "3":
                self.add()
            elif choice == "0":
                return
            else:
                print("Please choose 0-3")


if __name__ == "__main__":
    Weaknesses().run()
