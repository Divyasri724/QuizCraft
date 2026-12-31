# QuizCraft – Quiz Application

## About the Project
QuizCraft is a Python-based quiz application that allows users to play quizzes from different decks, answer multiple-choice and typed questions, and track their progress.

## Features
- Multiple quiz decks.
- Questions loaded from a JSON file.
- Object-oriented programming using Python classes.
- Multiple-choice questions with A, B, C, D options.
- Typed-answer questions.
- Automatic answer checking.
- Random question order.
- Player name-based progress tracking.
- Saves quiz results automatically.
- Displays attempts and best scores for each deck.
- Separate statistics for different players.

## Project Structure

QuizCraft/
- quiz.py
- questions.txt
- decks.json
- models.py
- storage.py
- main.py
- progress.json
- README.md

## Requirements
- Python 3 installed.
- VS Code or another Python editor.

## How to Run

1. Download or clone the project.
2. Open the QuizCraft folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python main.py
```

5. Enter your name.
6. Choose a quiz deck.
7. Answer the questions.
8. View your statistics from the main menu.

## How to Add Questions

Open `decks.json`.

Each deck contains a name and a list of questions.

### Multiple-Choice Question

```json
{
    "text": "Which function displays output in Python?",
    "answer": "print",
    "choices": ["input", "display", "print", "show"]
}
```

### Typed-Answer Question

```json
{
    "text": "What is the extension of a Python file?",
    "answer": ".py"
}
```

Add questions inside the appropriate deck's questions list.

## Technologies Used
- Python
- JSON
- File Handling
- Object-Oriented Programming

## Author
Divya Sri

## Internship

This project was built during the remote [Python internship](https://www.skill-me-intern.in/internships/python?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). This Week 1 milestone was reviewed and approved by the SkillMe team.

[![SkillMe Python internship](https://img.shields.io/static/v1?label=SkillMe&message=Python%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=5060)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=5060
