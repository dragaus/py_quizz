import unittest
from classes.question import question
from classes.quizz import quizz

class test_question(unittest.TestCase):

    def setUp(self):
        self.question = question("What is the capital of France?", "Paris", ["London", "Berlin", "Madrid"])

    def test_check_answer(self):
        self.assertTrue(self.question.check_answer("Paris"), "Expected 'Paris' to be the correct answer.")
        self.assertFalse(self.question.check_answer("London"), "Expected 'London' to be an incorrect answer.")

    def test_get_options(self):
        options = self.question.get_options()
        self.assertEqual(len(options), 4, "Expected 4 options.")
        self.assertIn("London", options, "Expected 'London' to be an option.")
        self.assertIn("Berlin", options, "Expected 'Berlin' to be an option.")
        self.assertIn("Madrid", options, "Expected 'Madrid' to be an option.")
        self.assertIn("Paris", options, "Expected 'Paris' to be an option.")

class test_quizz(unittest.TestCase):
    def setUp(self):
        self.question1 = question("What is the capital of France?", "Paris", ["Paris", "London", "Berlin", "Madrid"])
        self.question2 = question("What is 2 + 2?", "4", ["3", "4", "5", "6"])
        self.quizz = quizz([self.question1, self.question2])

    def test_get_next_question(self):
        self.assertIsNot(self.quizz.get_next_question(), None)
        self.assertIsNot(self.quizz.get_next_question(), None)
        self.assertIsNone(self.quizz.get_next_question())

    def test_submit_answer_all_correct(self):
        question_1 = self.quizz.get_next_question()
        self.assertIsNot(question_1, None)
        question_2, result = self.quizz.submit_answer(question_1, question_1.answer)
        self.assertTrue(result)
        question_3, result = self.quizz.submit_answer(question_2, question_2.answer)
        self.assertTrue(result)
        self.assertEqual(question_3, None)
        self.assertEqual(self.quizz.score, 2)

    def test_submit_answer_all_incorrect(self):
        question_1 = self.quizz.get_next_question()
        self.assertIsNot(question_1, None)
        question_2, result = self.quizz.submit_answer(question_1, "Incorrect Answer")
        self.assertFalse(result)
        self.assertIsNot(question_2, None)
        question_3, result = self.quizz.submit_answer(question_2, "Incorrect Answer")
        self.assertFalse(result)
        self.assertEqual(question_3, None)
        self.assertEqual(self.quizz.score, 0)

if __name__ == '__main__':
    unittest.main()