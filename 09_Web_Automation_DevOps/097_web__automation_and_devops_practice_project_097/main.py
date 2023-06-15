print("=== Web, Automation and DevOps Practice Project 097 ===")
questions = [
    ("What keyword starts a conditional in Python?", "if"),
    ("Which type stores whole numbers?", "int"),
    ("Which function displays text?", "print"),
]
score = 0
for question, answer in questions:
    if input(question + " ").strip().lower() == answer:
        print("Correct!")
        score += 1
    else:
        print("Answer:", answer)
print("Score:", score, "/", len(questions))
