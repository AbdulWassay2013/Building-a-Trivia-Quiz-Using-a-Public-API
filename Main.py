import requests,random
import requests,random
API_URL = "https://opentdb.com/api.php?amount=10&category=15&difficulty=medium&type=multiple"

def get_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data["results"]:
            return data["results"]
    return None
def quiz():
    questions = get_questions()
    if not questions:
        print("Failed to fetch Questions")
        return 
    score = 0
    print("Welcome to the quiz")
    for i,q in enumerate(questions,1):
        question = q["question"]
        correct = q["correct_answer"]
        incorrect = q["incorrect_answers"]
        options = incorrect+[correct]
        random.shuffle(options)
        print(f"question {i}:{question}")
        for j,option in enumerate(options,1):
            print(f"{j}.{option}")
        while True:
            try:
                choice = int(input("Enter your Answer 1-2-3-4: "))
                break
            except ValueError:
                pass
            print("Invalid Input")
        if options[choice-1] == correct:
            print("Correct")
            score += 1
        else:
            print("Wrong Answer.")
            print("Correct Answer",correct)
        print(f"Final Score- {score}/{len(questions)}")
quiz()

def get_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data["response_code"] == 0 and data["results"]:
            return data["results"]
    return None
def quiz():
    questions = get_questions()
    if not questions:
        print("Failed to fetch Questions")
        return 
    score = 0
    print("Welcome to the quiz")
    for i,q in enumerate(questions,1):
        question = q["question"]
        correct = q["correct_answer"]
        incorrect = q["incorrect_answers"]
        options = incorrect+[correct]
        random.shuffle(options)
        print(f"question {i}:{question}")
        for j,option in enumerate(options,1):
            print(f"{j}.{option}")
        while True:
            try:
                choice = int(input("Enter your Answer 1-2-3-4: "))
                break
            except ValueError:
                pass
            print("Invalid Input")
        if options[choice-1] == correct:
            print("Correct")
            score += 1
        else:
            print("Wrong Answer.")
            print("Correct Answer",correct)
        print(f"Final Score- {score}/{len(questions)}")
quiz()