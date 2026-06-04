questions = {
    "What is the capital of France?": "paris",
    "Which language is used for AI and ML?": "python",
    "What is 5 * 6?": "30"
}

score = 0

for question, answer in questions.items():
    user_answer = input(question + " ").lower()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print(f"\nFinal Score: {score}/{len(questions)}")
