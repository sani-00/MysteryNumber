"""Command-line entry point for THE MYSTERY NUMBER."""

from mystery_number.game import Difficulty, NumberGame, Player, attempt_countdown
from mystery_number.scoreboard import ScoreBoard


def choose_difficulty() -> Difficulty:
    """Ask the player to choose a difficulty level."""
    choices = {
        "1": Difficulty("Easy", 1, 20, 7, 10),
        "2": Difficulty("Medium", 1, 50, 6, 20),
        "3": Difficulty("Hard", 1, 100, 5, 30),
    }

    while True:
        print("\n[1] EASY   [2] MEDIUM   [3] HARD")
        choice = input("Choose difficulty: ").strip()
        if choice in choices:
            return choices[choice]
        print("Please choose 1, 2, or 3.")


def play_game(score_board: ScoreBoard) -> None:
    """Run one game and save the player's score."""
    name = input("Enter your player name: ").strip()
    if not name:
        name = "Unknown Player"

    player = Player(name)
    difficulty = choose_difficulty()
    game = NumberGame(difficulty)

    print("\nA secret number is waiting...")
    print(f"Guess a number from {difficulty.minimum} to {difficulty.maximum}.")

    won = False
    for remaining in attempt_countdown(difficulty.attempts):
        while True:
            raw_guess = input(f"\nAttempts remaining: {remaining} | Your guess: ").strip()
            try:
                guess = int(raw_guess)
            except ValueError:
                print("Please enter a whole number.")
                continue

            if not difficulty.minimum <= guess <= difficulty.maximum:
                print(
                    f"Enter a number between {difficulty.minimum} "
                    f"and {difficulty.maximum}."
                )
                continue
            break

        result = game.check_guess(guess)
        if result == "CORRECT":
            player.score = difficulty.base_score + (remaining - 1) * 5
            print("\n*** YO2U FOUND THE MYSTERY NUMBER! ***")
            print(f"Your score: {player.score}")
            won = True
            break
        if result == "TOO LOW":
            print("TOO LOW — try a HIGHER number.")
        else:
            print("TOO HIGH — try a LOWER number.")

    if not won:
        print("\nGAME OVER. The mystery number was", game.secret_number)
        player.score = 0

    if not score_board.add_score(player):
        print("Your score could not be saved. Please check the data folder.")


def show_high_scores(score_board: ScoreBoard) -> None:
    """Display the five highest saved scores."""
    scores = score_board.top_scores(5)
    print("\n========== HIGH SCORES ==========")
    if not scores:
        print("No scores yet. Be the first player!")
        return

    for rank, player in enumerate(scores, start=1):
        print(f"{rank}. {player.name} — {player.score} points")


def show_instructions() -> None:
    """Explain the rules."""
    print("\n========== HOW TO PLAY ==========")
    print("1. Choose Easy, Medium, or Hard.")
    print("2. Guess the secret number before attempts run out.")
    print("3. TOO LOW means guess higher; TOO HIGH means guess lower.")
    print("4. Invalid entries do not use an attempt.")
    print("5. A win earns base points plus 5 points per unused attempt.")


def main() -> None:
    """Show the main menu and respond to the player's choice."""
    score_board = ScoreBoard()

    while True:
        print("\n================================")
        print("       THE MYSTERY NUMBER")
        print("================================")
        print("[1] START GAME")
        print("[2] HIGH SCORES")
        print("[3] HOW TO PLAY")
        print("[4] EXIT")
        choice = input("Select an option: ").strip()

        if choice == "1":
            play_game(score_board)
        elif choice == "2":
            show_high_scores(score_board)
        elif choice == "3":
            show_instructions()
        elif choice == "4":
            print("Thanks for playing. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1–4.")


if __name__ == "__main__":
    main()
