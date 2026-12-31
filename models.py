import random
from datetime import datetime


class Question:
    """Represents a single quiz question."""

    def __init__(self, text, answer, choices=None):
        self.text = text
        self.answer = answer
        self.choices = choices or []

    def check(self, answer):
        """Check whether the user's answer is correct."""

        answer = answer.strip().lower()

        if self.choices:
            if answer.upper() in ["A", "B", "C", "D"]:
                index = ord(answer.upper()) - ord("A")

                if index < len(self.choices):
                    answer = self.choices[index].lower()

        return answer == self.answer.strip().lower()


class Deck:
    """Stores a collection of quiz questions."""

    def __init__(self, name, questions):
        self.name = name
        self.questions = [
            Question(
                question["text"],
                question["answer"],
                question.get("choices")
            )
            for question in questions
        ]


class QuizSession:
    """Runs a quiz round and calculates the result."""

    def __init__(self, deck):
        self.deck = deck

    def run(self):
        """Start a quiz round and return its result."""

        questions = self.deck.questions.copy()
        random.shuffle(questions)

        score = 0

        print(f"\n========== {self.deck.name} QUIZ ==========")

        for number, question in enumerate(questions, start=1):
            print(f"\nQuestion {number}: {question.text}")

            if question.choices:
                for index, choice in enumerate(question.choices):
                    print(f"{chr(65 + index)}) {choice}")

            answer = input("Your answer: ")

            if question.check(answer):
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! Correct answer: {question.answer}")

        result = {
            "deck": self.deck.name,
            "score": score,
            "total": len(questions),
            "date": datetime.now().isoformat()
        }

        return result