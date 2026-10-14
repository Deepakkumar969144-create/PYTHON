
print("--------------------------------")
print("        welcome to KBC quiz game")
print("--------------------------------")

questions = [
    {"question": "what is the capital of india?" , "options": ["a. mumbai","b.delhi", "c.kolkata", "d.chennai"], "answer" : "b"},
    {"question": "which language is used for data science?" , "options": ["a.python", "b.html", "c.css", "d.sql"] , "answer" : "a"},
    {"question": "which keyword is used to define a function in python?", "options": ["a.function", "b.define", "c.def", "d.fun"], "answer" : "c"},
    {"question ": "which data type is immutable in python?", "optionns": ["a.list", "b.tuple", "c.dictionary", "d.set"], "answer" : "b"},
    {"question": "what is the your state?" , "options": ["a. maharashtra", "b. karnataka", "c. madhya pradesh", "d.uttar pradesh"], "answer" : "c"} 
    ]

score = 0

for i , q in enumerate(questions, start = 1):
    print("\nquestion" , i)
    print(q["question"])

    for option in q["options"]:
        print(option)

    user_answer = input("enter your answer ( a/b/c/d ):" )
    if user_answer == q["answer"]:
        print("correct answer")
        score += 1
    else:
        print("wrong answer")
        print("correct answer was : " , q["answer"])

print("\n================================")
print("           GAME OVER")
print("your score : " , score , "/" , len(questions))
print("thank you for playing KBC quiz game")
