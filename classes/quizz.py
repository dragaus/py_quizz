import random
from classes.question import question

class quizz:
    def __init__(self, questions: list[question]):
        random.shuffle(questions)
        self.questions = questions
        self.score = 0
        self.current_question_index = 0

    def get_next_question(self):
        if self.current_question_index < len(self.questions):
            question = self.questions[self.current_question_index]
            self.current_question_index += 1
            return question
        else:
            return None

    def submit_answer(self, answer: str):
        result = self.questions[self.current_question_index - 1].check_answer(answer)
        if result:
            self.score += 1
        return (self.get_next_question(), result)