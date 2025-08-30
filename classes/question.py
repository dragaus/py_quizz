import random
class question:
    def __init__(self, question: str, answer: str, options: list[str]):
        self.question = question
        self.answer = answer
        self.options = options

    def check_answer(self, user_answer: str) -> bool:
        return user_answer == self.answer

    def get_options(self) -> list[str]:
        full_options = self.options.copy()
        full_options.append(self.answer)
        random.shuffle(full_options)
        return full_options