score = 0
questions = [
    ["1. Which language is used for AI?",
     "A. Python", "B. HTML", "C. CSS", "D. SQL", "A"],

    ["2. What is the brain of a computer?",
     "A. RAM", "B. CPU", "C. Mouse", "D. Keyboard", "B"],

    ["3. Which is used to design web pages?",
     "A. Python", "B. Java", "C. HTML", "D. C", "C"],

    ["4. Which symbol is used for comments in Python?",
     "A. //", "B. #", "C. /*", "D. @", "B"],

    ["5. Which is a database?",
     "A. MySQL", "B. HTML", "C. CSS", "D. Python", "A"],

    ["6. Which function displays output in Python?",
     "A. input()", "B. print()", "C. scan()", "D. read()", "B"],

    ["7. Which one is an operating system?",
     "A. Windows", "B. HTML", "C. Java", "D. MySQL", "A"],

    ["8. What is the extension of Python files?",
     "A. .java", "B. .html", "C. .py", "D. .css", "C"],

    ["9. Which device is used to type?",
     "A. Monitor", "B. Keyboard", "C. Mouse", "D. Printer", "B"],

    ["10. Which loop is used in Python?",
     "A. for", "B. repeat", "C. do", "D. until", "A"]
]
for q in questions:
    print("\n" + q[0])
    print(q[1])
    print(q[2])
    print(q[3])
    print(q[4])
    answer = input("Enter your answer (A/B/C/D): ").upper()
    if answer in ["A", "B", "C", "D"]:
        if answer == q[5]:
            print("Correct answer!")
            score += 1
        else:
            print("Wrong answer!")
    else:
        print("Invalid answer!")
print("\n--- QUIZ RESULT ---")
print("Total Questions: 10")
print("Your Score:", score, "/ 10")
print("Percentage:", score * 10, "%")