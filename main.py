from question_model import Question
from quiz_brain import QuizBrain
from data import question_data

question_bank = []
for question in question_data:
    text = question['text']
    answer = question['answer']
    question_obj = Question(text, answer)
    question_bank.append(question_obj)

# for question in question_bank:
#     print("Text:", question.text)
#     print("A:", question.answer)


quiz = QuizBrain(question_bank)
while quiz.end_game():
    while quiz.still_has_questions():
        quiz.next_question()
