# Python Quiz

questions = (
    "Which planet is known as the Red Planet?",
    "How many sides does a triangle have?",
    "What is the largest mammal?",
    "What does CPU stand for?",
    "Which keyword defines a function in Python?",
)

options = (
    ("A. Mars", "B. Venus", "C. Jupiter", "D. Saturn"),
    ("A. Two", "B. Three", "C. Four", "D. Five"),
    ("A. Elephant", "B. Giraffe", "C. Blue whale", "D. Hippopotamus"),
    (
        "A. Central Processing Unit",
        "B. Computer Personal Utility",
        "C. Central Program User",
        "D. Core Power Unit",
    ),
    ("A. def", "B. function", "C. fun", "D. define"),
)

answers = ("A", "B", "C", "A", "A")
guesses = []
score = 0

print("Welcome to the Python Quiz!")

for question_number, question in enumerate(questions):
    print(f"\n{question_number + 1}. {question}")
    for option in options[question_number]:
        print(option)

    guess = input("Your answer (A-D): ").strip().upper()
    while guess not in ("A", "B", "C", "D"):
        guess = input("Please enter A, B, C, or D: ").strip().upper()
    guesses.append(guess)

    if guess == answers[question_number]:
        print("Correct!")
        score += 1
    else:
        print(f"Incorrect. The correct answer is {answers[question_number]}.")


print(f"\nQuiz complete! Your score: {score}/{len(questions)}")
