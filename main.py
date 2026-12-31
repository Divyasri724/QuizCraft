from models import Deck, QuizSession
from storage import load_decks, add_result, get_player_stats


def display_stats(player_name):
    stats = get_player_stats(player_name)

    print("\n========== YOUR STATISTICS ==========")

    if not stats:
        print("No quiz attempts yet!")
        return

    for deck, details in stats.items():
        print(f"\nDeck: {deck}")
        print(f"Attempts: {details['attempts']}")
        print(f"Best Score: {details['best_score']:.2f}%")


def main():
    print("========== WELCOME TO QUIZCRAFT ==========")

    player_name = input("Enter your name: ").strip()

    if not player_name:
        player_name = "Guest"

    deck_data = load_decks()

    if not deck_data:
        print("No quiz decks available!")
        return

    decks = [
        Deck(item["name"], item["questions"])
        for item in deck_data
    ]

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Choose Deck and Play")
        print("2. View My Stats")
        print("3. Quit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print("\nAvailable Decks:")

            for index, deck in enumerate(decks, start=1):
                print(f"{index}. {deck.name}")

            try:
                deck_choice = int(input("\nChoose a deck: "))

                if deck_choice < 1 or deck_choice > len(decks):
                    print("Invalid deck selection!")
                    continue

            except ValueError:
                print("Please enter a valid number!")
                continue

            selected_deck = decks[deck_choice - 1]

            session = QuizSession(selected_deck)
            result = session.run()

            add_result(player_name, result)

            percentage = (
                result["score"] / result["total"] * 100
                if result["total"] > 0 else 0
            )

            print("\n========== QUIZ RESULT ==========")
            print(f"Player: {player_name}")
            print(f"Deck: {result['deck']}")
            print(f"Score: {result['score']}/{result['total']}")
            print(f"Percentage: {percentage:.2f}%")

            print("\nYour progress has been saved!")

        elif choice == "2":
            display_stats(player_name)

        elif choice == "3":
            print("\nThank you for playing QuizCraft!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()