from question import Question

questions_prompt = [
    "what color are apples?\n(a)red/Green\n(b)orange\n(c)purple\n\n"
    "what color are bananas?\n(a)teal\n(b)red\n(c)yellow\n\n"
]

questions = [
    Question(questions_prompt[0], "a"),
    Question(questions_prompt[0], "c"),
]

def run_test(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer == question.answer:
            score += 1
    print("You got "+ str(score) + "/" + str(len(questions)) + "correct" )

run_test(questions)