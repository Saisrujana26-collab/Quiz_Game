import json
import os

class QuizBrain:
    def __init__(self, filename='questions.json'):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        filepath = os.path.join(current_dir, filename)
        with open(filepath, 'r') as f:
            self.questions = json.load(f)
        self.current_index = 0
        self.score = 0

    def get_question(self):
        if self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    def check_answer(self, selected):
        correct = self.questions[self.current_index]['answer']
        if selected == correct:
            self.score += 1
            return True
        return False

    def next_question(self):
        self.current_index += 1

    def has_more_questions(self):
        return self.current_index < len(self.questions)
