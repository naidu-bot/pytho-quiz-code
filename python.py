questions = [
    {
        "question": "What is the output of print(2 ** 3)?",
        "options": ["6", "8", "9", "5"],
        "answer": 2
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "define", "function"],
        "answer": 2
    },
    {
        "question": "What is the output of print(len('Python'))?",
        "options": ["5", "6", "7", "8"],
        "answer": 2
    },
    {
        "question": "Which data type is immutable?",
        "options": ["List", "Dictionary", "Tuple", "Set"],
        "answer": 3
    },
    {
        "question": "Which operator is used for logical AND?",
        "options": ["and", "&", "|", "&&"],
        "answer": 1
    },
    {
        "question": "What does the function input() do?",
        "options": ["Displays output", "Takes user input", "Terminates loop", "None"],
        "answer": 2
    },
    {
        "question": "What is the correct file extension for Python files?",
        "options": [".pyth", ".pt", ".py", ".python"],
        "answer": 3
    },
    {
        "question": "Which of these is a loop structure?",
        "options": ["for", "repeat", "define", "lambda"],
        "answer": 1
    },
    {
        "question": "Which function displays output on screen?",
        "options": ["scan()", "input()", "print()", "display()"],
        "answer": 3
    },
    {
        "question": "What is the result of 5//2 in Python?",
        "options": ["2.5", "3", "2", "2.0"],
        "answer": 3
    },
]

correct = 0
incorrect = 0

for idx, q in enumerate(questions):
    print("Question", idx + 1, ":", q["question"])
    for i, option in enumerate(q["options"]):
        print(str(i + 1) + ".", option)
    while True:
        user_input = input("Enter option number (1-4): ")
        if user_input == "":
            print("You must enter an option (1-4).")
            continue
        try:
            user_input = int(user_input)
            if user_input < 1 or user_input > 4:
                print("Invalid choice! Please enter a valid option (1-4).")
                continue
            if user_input == q["answer"]:
                print("Correct!")
                correct += 1
            else:
                print("Incorrect! The correct answer was:", q["options"][q["answer"] - 1])
                incorrect += 1
            break  
        except ValueError:
            print("Invalid input! Please enter a valid option (1-4).")
            continue

print("Quiz finished!")
print("Total Correct Answers:", correct)
print("Total Incorrect Answers:", incorrect)
