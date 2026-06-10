questions = [
    {
        "question": "What is the capital of India?",
        "options":[ " A - sambalpur","B - Delhi" ],
        "answer": "B"
    },
    {
        "question": "What is 2 + 2?",
         "options":[ " A - 4","B - 5" ],
        "answer": "A"
    }
]

score = 0
Total=0
percentage=0

for q in questions:

    print(q["question"])
    print(q["options"])
    Total += 1

    user_answer = input("Enter your answer: ")

    if user_answer.upper() == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("Quiz Finished!")
print("Your score is:", score)
percentage = score / Total * 100
print(f"total pertcentage score  is {percentage}%")
