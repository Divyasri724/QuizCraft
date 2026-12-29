import random


# Load questions from the text file
def load_questions(path):
    questions = []

    try:
        with open(path, "r") as file:
            for line in file:
                line = line.strip()

                # Skip blank or incorrectly formatted lines
                if not line or "|" not in line:
                    continue

                question, answer = line.split("|", 1)

                questions.append({
                    "question": question.strip(),
                    "answer": answer.strip()
                })

    except FileNotFoundError:
        print("Error: Questions file not found!")

    return questions


# Ask a question and check the answer
def ask_question(q):
    print("\n" + q["question"])

    user_answer = input("Your answer: ")

    if user_answer.strip().lower() == q["answer"].strip().lower():
        print("Correct! ✓")
        return True
    else:
        print("Wrong answer!")
        print("Correct answer:", q["answer"])
        return False


# Calculate and display the final score
def show_score(score, total, wrong_answers):
    percentage = (score / total) * 100 if total > 0 else 0

    print("\n========== QUIZ RESULTS ==========")
    print(f"Total Questions: {total}")
    print(f"Correct Answers: {score}")
    print(f"Wrong Answers: {total - score}")
    print(f"Final Score: {percentage:.2f}%")

    if wrong_answers:
        print("\nQuestions you got wrong:")

        for item in wrong_answers:
            print("\nQuestion:", item["question"])
            print("Correct Answer:", item["answer"])
    else:
        print("\nExcellent! All answers are correct!")


# Run the quiz
def run_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No valid questions available!")
        return

    while True:
        random.shuffle(questions)

        print("\n========== WELCOME TO QUIZCRAFT ==========")
        print(f"Available Questions: {len(questions)}")

        try:
            total = int(input("How many questions do you want to answer? "))

            if total <= 0 or total > len(questions):
                print("Please enter a valid number of questions.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        selected_questions = questions[:total]

        score = 0
        wrong_answers = []

        for q in selected_questions:
            result = ask_question(q)

            if result:
                score += 1
            else:
                wrong_answers.append(q)

        show_score(score, total, wrong_answers)

        play_again = input("\nPlay again? (y/n): ").strip().lower()

        if play_again != "y":
            print("\nThank you for playing QuizCraft!")
            break


# Main program
if __name__ == "__main__":
    run_quiz()