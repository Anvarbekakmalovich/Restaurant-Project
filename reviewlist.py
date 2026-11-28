class ReviewList:
    def __init__(self):
        self.reviews = [
            {
                "author": "Саодат М",
                "rating": 5,
                "date": "19 июля 2025",
                "comment": (
                    "Мне очень понравились блюда Хорезмской кухни , обслуживание на"
                    " высшем уровне, блюда свежего приготовления, мясные блюда"
                    " приготовлены мягко , без какого либо изъяна👏"
                ),
                "response": "",
            },
            {
                "author": "Эля",
                "rating": 5,
                "date": "4 декабря 2025",
                "comment": (
                    "сервис 5/5 - быстрая подача\n"
                    "еда 4/5 - плов отличный, но тухум борак не сильно зашел\n"
                    "атмосфера 5/5 - спокойно, фоновая легкая музыка"
                ),
                "response": "",
            },
            {
                "author": "",
                "rating": 5,
                "date": "5 дней назад",
                "comment": (
                    "Часто бываю очень хороший плов в Ташкенте именно национальная"
                    " хорезмская кухня"
                ),
                "response": "",
            },
            {
                "author": "Тургун Миноваров",
                "rating": 4,
                "date": "9 января",
                "comment": (
                    "Был несколько раз, всё время разное качество приготовления,"
                    " обслуживание немного долгое, цены не дешёвые"
                ),
                "response": "",
            },
            {
                "author": "Евгения К.",
                "rating": 1,
                "date": "22 марта 2025",
                "comment": (
                    "Не могу оценить кухню, так как не удалось сделать заказ."
                    " Обслуживание на нуле. За столик посадить посадили, а обслужить не"
                    " удосужились. Просидели минут 20, никто так и не подошел."
                    " Развернулись и ушли"
                ),
                "response": "",
            },
            {
                "author": "Адиль",
                "rating": 5,
                "date": "16 декабря 2024",
                "comment": (
                    "Самая лучшая хорезмская кухня в городе, очень вкусно, прекрасное"
                    " обслуживание"
                ),
                "response": "",
            },
        ]

    def show_reviews(self):
        if not self.reviews:
            print("No reviews yet.")
            print()
            return

        print("="*50)
        print("         CUSTOMER REVIEW LIST (Khanate)")
        print("="*50)

        for i, item in enumerate(self.reviews, start=1):
            if item["author"] != "":
                print(f"{i}. {item['author']}")
            else:
                print(f"{i}. Anonymous")

            print(f"    Rating: {item['rating']} | Date: {item['date']}")

            lines = item["comment"].split("\n")
            for line in lines:
                words = line.split(" ")
                current_line = ""
                for word in words:
                    if current_line == "":
                        current_line = word
                    elif len(current_line) + len(word) + 1 <= 46:
                        current_line = current_line + " " + word
                    else:
                        print("   ", current_line)
                        current_line = word
                if current_line != "":
                    print("   ", current_line)

            if item["response"] != "":
                print(f"    -> Response: {item['response']}")

            print("-"*50)
        print()

    def respond_menu(self):
        self.show_reviews()
        while True:
            try:
                review_number = int(input("Enter the review number to respond to (0 to exit): "))
            except ValueError:
                print("Please enter a valid number!")
                print()
                continue

            if 1 <= review_number <= len(self.reviews):
                review = self.reviews[review_number - 1]
                if review["response"] != "":
                    while True:
                        answer = input("This review already has a response. Replace it? (yes/no): ").strip().lower()
                        if answer in ("yes", "no"):
                            break
                        print("Please enter only yes or no.")
                    if answer == "no":
                        print("Cancelled.")
                        print()
                        break
                reply_text = input("Enter your response: ").strip()
                while reply_text == "":
                    print("Response cannot be empty.")
                    reply_text = input("Enter your response: ").strip()
                review["response"] = reply_text
                print("Response added successfully!")
                print()
                break
            elif review_number == 0:
                break
            else:
                print("Invalid review number!")
                print()

    def show_responses(self):
        has_response = False
        for item in self.reviews:
            if item["response"] != "":
                has_response = True
                break

        if not has_response:
            print("No responses yet.")
            print()
            return

        print("="*50)
        print("            RESPONSES (Khanate)")
        print("="*50)

        for i, item in enumerate(self.reviews, start=1):
            if item["response"] != "":
                if item["author"] != "":
                    print(f"{i}. {item['author']}")
                else:
                    print(f"{i}. Anonymous")

                print(f"    Rating: {item['rating']} | Date: {item['date']}")
                print("    Response:")

                lines = item["response"].split("\n")
                for line in lines:
                    words = line.split(" ")
                    current_line = ""
                    for word in words:
                        if current_line == "":
                            current_line = word
                        elif len(current_line) + len(word) + 1 <= 46:
                            current_line = current_line + " " + word
                        else:
                            print("   ", current_line)
                            current_line = word
                    if current_line != "":
                        print("   ", current_line)

                print("-"*50)
        print()

    def run(self):
        while True:
            print("1. Show reviews")
            print("2. Respond to review")
            print("3. Show responses")
            print("0. Back")
            try:
                c = int(input("Choose option 0-3: "))
            except ValueError:
                print("Please enter a number (0-3)")
                print()
                continue
            print()

            if c == 1:
                self.show_reviews()
            elif c == 2:
                self.respond_menu()
            elif c == 3:
                self.show_responses()
            elif c == 0:
                break
            else:
                print("Only 4 options (0-3)")
                print()


if __name__ == "__main__":
    ReviewList().run()
