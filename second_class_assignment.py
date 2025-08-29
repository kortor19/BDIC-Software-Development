"""
Assignment: Develop  10 CBT questions, that once you answer, it should
tell you Correct or Wrong and add up you Total Score.
Operators to use are:- =, ==, +=, !=, >, <, %, **, +, -, *
"""

print("General CTB Test for Applicants")
print("Instructions: Read each question carefully before you answer")

#variable initialization for score
score = 0
marks_per_question = 10

ctb_questions = [
    {"question": "1. What is 5 + 5? ", "answer": 10},
    {"question": "2. What is 5 + 20? ", "answer": 25},
    {"question": "3. What is 30 - 15? ", "answer": 15},
    {"question": "4. What is 5 * 5? ", "answer": 25},
    {"question": "5. What is 50 % 4? ", "answer": 2},
    {"question": "6. What is 100 / 5? ", "answer": 20.0},
    {"question": "7. What is 5 ** 5? ", "answer": 3125},
    {"question": "8. Is 5 == 5? (True/False) ", "answer": True},
    {"question": "9. Is 7 != 7? (True/False) ", "answer": False},
    {"question": "10.  Is 10 > 7? (True/False) ", "answer": True}
]

for item in ctb_questions:
    user_answer = input(item["question"] + "")

    #convert input by uses
    if isinstance(item["answer"], bool):
        if user_answer.lower() in ["true", "yes", "y", "t", "1"]:
            user_answer = True
        else:
            user_answer = False
    else:
        user_answer = float(user_answer)

#check answer
    if user_answer == item["answer"]:
        print("Excellent! \n")
        score += marks_per_question
    else:
        print("Incorrect answer! \n")
print(f" Your total score is {score} out of 100")