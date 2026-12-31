import json
import os


DECKS_FILE = "decks.json"
PROGRESS_FILE = "progress.json"


def load_decks():
    """Load quiz decks from the JSON file."""

    try:
        with open(DECKS_FILE, "r") as file:
            data = json.load(file)

        return data["decks"]

    except FileNotFoundError:
        print("Error: decks.json not found!")
        return []

    except (json.JSONDecodeError, KeyError):
        print("Error: Invalid decks.json file!")
        return []


def load_progress():
    """Load saved player progress."""

    if not os.path.exists(PROGRESS_FILE):
        save_progress({})
        return {}

    try:
        with open(PROGRESS_FILE, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        return {}


def save_progress(progress):
    """Save player progress to JSON."""

    with open(PROGRESS_FILE, "w") as file:
        json.dump(progress, file, indent=4)


def add_result(player_name, result):
    """Save a quiz result for a player."""

    progress = load_progress()

    if player_name not in progress:
        progress[player_name] = []

    progress[player_name].append(result)

    save_progress(progress)


def get_player_stats(player_name):
    """Calculate attempts and best score for each deck."""

    progress = load_progress()
    player_results = progress.get(player_name, [])

    stats = {}

    for result in player_results:
        deck = result["deck"]

        if deck not in stats:
            stats[deck] = {
                "attempts": 0,
                "best_score": 0
            }

        stats[deck]["attempts"] += 1

        total = result["total"]

        percentage = (
            result["score"] / total * 100 if total > 0 else 0
        )

        stats[deck]["best_score"] = max(
            stats[deck]["best_score"],
            percentage
        )

    return stats