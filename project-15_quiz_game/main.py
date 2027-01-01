
print("===== PYTHON QUIZ GAME =====")

questions = [
    {
        "question": "1. Which language is used for Python development?",
        "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
        "answer": "B"
    },
    {
        "question": "2. Which function displays output in Python?",
        "options": ["A. input()", "B. print()", "C. output()", "D. show()"],
        "answer": "B"
    },
    {
        "question": "3. Which data type stores True or False?",
        "options": ["A. String", "B. Integer", "C. Boolean", "D. List"],
        "answer": "C"
    },
    {
        "question": "4. Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"
    },
    {
        "question": "5. Which loop repeats while a condition is true?",
        "options": ["A. for", "B. while", "C. if", "D. def"],
        "answer": "B"
    }
]

def play_quiz():
    score = 0

    for item in questions:
        print("\n" + item["question"])

        for option in item["options"]:
            print(option)

        user_answer = input("Enter your answer (A/B/C/D): ").upper()

        while user_answer not in ["A", "B", "C", "D"]:
            print("Invalid input! Please enter A, B, C, or D.")
            user_answer = input("Your answer: ").upper()

        if user_answer == item["answer"]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", item["answer"])

    print("\n===== QUIZ RESULTS =====")
    print("Your score:", score, "/", len(questions))

    percentage = (score / len(questions)) * 100
    print("Percentage:", percentage, "%")

    if percentage >= 80:
        print("Excellent performance!")
    elif percentage >= 50:
        print("Good effort!")
    else:
        print("Keep practising!")

while True:
    play_quiz()

    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        print("Thanks for playing!")
        break
