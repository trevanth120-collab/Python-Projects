
questions = [
    {
        "question": "Python is a programming language.",
        "answer": True
    },
    {
        "question": "The Earth is flat.",
        "answer": False
    },
    {
        "question": "HTML is used to structure web pages.",
        "answer": True
    },
    {
        "question": "A list in Python is immutable.",
        "answer": False
    },
    {
        "question": "The sun rises in the east.",
        "answer": True
    },
    {
        "question": "Python uses indentation to define code blocks.",
        "answer": True
    },
    {
        "question": "SQL is used to manage databases.",
        "answer": True
    },
    {
        "question": "A dictionary stores data in key-value pairs.",
        "answer": True
    },
    {
        "question": "JavaScript and Java are the same language.",
        "answer": False
    },
    {
        "question": "A tuple in Python is mutable.",
        "answer": False
    }
]

score = 0

print("=" * 40)
print("       TRUE OR FALSE QUIZ")
print("=" * 40)

for number, item in enumerate(questions, start=1):
    print(f"\nQuestion {number}: {item['question']}")

    user_answer = input("Enter True or False: ").strip().lower()

    while user_answer not in ["true", "false"]:
        print("Invalid input! Please enter True or False.")
        user_answer = input("Enter True or False: ").strip().lower()

    correct_answer = item["answer"]

    if user_answer == str(correct_answer).lower():
        print("Correct answer!")
        score += 1
    else:
        print(f"Wrong answer! Correct answer: {correct_answer}")

    print(f"Current Score: {score}/{number}")

print("\n" + "=" * 40)
print("           QUIZ COMPLETED")
print("=" * 40)
print(f"Final Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100
print(f"Percentage: {percentage:.1f}%")

if percentage == 100:
    print("Excellent! Perfect score!")
elif percentage >= 70:
    print("Great job!")
elif percentage >= 40:
    print("Good effort! Keep practicing.")
else:
    print("Keep learning. You can improve!")

print("=" * 40)
