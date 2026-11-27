class Weaknesses:
    def __init__(self):
        self.problems = [
            "Several chairs are broken",
            "Old menu design",
            "Old design of a building",
            "lack of space for children playground in the ground floor",
            "Lack of waiters",
            "Lack of cleaners",
            "Poor ventilation in the kitchen",
            "Not enough parking spaces",
            "Weak Wi-Fi signal",
            "Noisy air conditioning"
        ]
        self.history = []  

    def ask_solution(self, problem):
        while True:
            solution = input(f'How was "{problem}" solved?: ').strip()
            if solution == "":
                print("Please enter a solution")
                continue
            return solution

    def show(self):
        if not self.problems:
            print("--! No Problems found !--")
            print()
        else:
            print("==== WEAKNESSES ====")
            for i, problem in enumerate(self.problems, start=1):
                print(f"{i}. {problem}")
            print("-" * 40)
            print()

    def show_history(self):
        if not self.history:
            print(" ==== HISTORY IS EMPTY ==== ")
            print()
            return
        print(" ==== HISTORY ==== ")
        for i, (problem, solution) in enumerate(self.history, start=1):
            print(f"{i}. Problem: {problem}")
            print(f"   Solution: {solution}")
        print("-" * 40)
        print()

    def solve_all(self):
        if not self.problems:
            print("--! No problems found !--")
            print()
            return
        while True:
            answer = input("Mark all problems as solved? (yes/no): ").strip().lower()
            if answer == "yes":
                for problem in self.problems:                 
                    solution = self.ask_solution(problem)     
                    self.history.append((problem, solution))  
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
            print("--! No problems found !--")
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
                print()
                print(self.problems[number-1])
                while True:
                    sure = input("Is that problem solved? (yes/no): ").strip().lower() 
                    if sure == "yes":
                        problem = self.problems[number - 1]       
                        solution = self.ask_solution(problem)     
                        self.history.append((problem, solution))  
                        self.problems.pop(number - 1)
                        print("Problem is solved")
                        print()
                        break
                    elif sure == "no":
                        print("Problem is not solved.")
                        break
                    else:
                        print("Please enter yes or no.")
                if not self.problems:
                    print("--! All problems are solved !--")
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
            print("Weakness is added")
            print()
            break

    def run(self):
        while True:
            print()
            self.show()
            print()
            print("1 Mark all problems as solved")
            print("2 Mark a problem as solved")
            print("3 Add a weakness")
            print("4 Show history")              
            print("0 Back")
            print()
            choice = input("Choose: ").strip()

            if choice == "1":
                self.solve_all()
            elif choice == "2":
                self.solve_one()
            elif choice == "3":
                self.add()
            elif choice == "4":                  
                self.show_history()             
            elif choice == "0":
                return
            else:
                print("Please choose 0-4")       


if __name__ == "__main__":
    Weaknesses().run()
