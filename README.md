# QuizCraft – Terminal Quiz Application

## About the Project
QuizCraft is a simple Python-based terminal quiz application that allows users to answer randomly selected questions and view their final scores.

## Features
- Loads questions from a text file.
- Supports at least 10 questions.
- Randomly shuffles questions.
- Allows users to choose the number of questions.
- Checks answers without considering uppercase or lowercase letters.
- Displays correct and incorrect answers.
- Calculates the final score and percentage.
- Provides an option to play again.
- Skips blank or incorrectly formatted lines.

## Project Structure

QuizCraft/
- quiz.py
- questions.txt
- README.md

## Requirements
- Python 3 installed.
- Any code editor (VS Code recommended).

## How to Run

1. Download or clone the project.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python quiz.py
```

5. Enter the number of questions you want to answer.
6. Answer the questions and view your results.

## How to Add Questions

Open `questions.txt` and add questions using this format:

```text
Question|Answer
```

Example:

```text
What is Python?|Programming Language
```

Each question and answer must be written on a separate line.

## Technologies Used
- Python
- Random Module
- File Handling

## Author
Divya Sri