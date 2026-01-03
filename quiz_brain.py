class QuizBrain:

    def __init__(self, questions):
        self.current_question = 0
        self.questions = questions
        self.score = 0

    def still_has_questions(self):
        return self.current_question < len(self.questions)
        
    def next_question(self):
        current_question = self.questions[self.current_question]
        self.current_question += 1
        user_answer = input(f"Q.{self.current_question}: {current_question.text} (True/False): ")
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, answer, correct_answer):
        if answer.lower() == correct_answer.lower():
            self.score += 1
        print("The correct answer was:", correct_answer + "\n")

    def end_game(self):
        if self.current_question == len(self.questions):
            print("Your final score is:", self.score, "/", len(self.questions))
            play_again = input("Would you like to play again? (y/n) ")
            if play_again.lower() == "y":
                self.current_question = 0
                self.score = 0
                
            else:
                print("Game ended.")
                return False
        return True
