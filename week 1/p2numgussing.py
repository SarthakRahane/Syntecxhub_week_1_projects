# ============================================
#   Syntecxhub Internship - Week 1, Project 2
#   Number Guessing Game
# ============================================

import random

# ---------- Difficulty Settings ----------

DIFFICULTY_LEVELS = {
    '1': {'name': 'Easy',   'min': 1,   'max': 50,   'max_attempts': 10},
    '2': {'name': 'Medium', 'min': 1,   'max': 100,  'max_attempts': 7},
    '3': {'name': 'Hard',   'min': 1,   'max': 500,  'max_attempts': 5},
}

# ---------- Helper Functions ----------

def choose_difficulty():
    """Display difficulty menu and return the chosen level config."""
    print("\n  Select Difficulty Level:")
    print("  [1] Easy   → 1 to 50   (10 attempts)")
    print("  [2] Medium → 1 to 100  ( 7 attempts)")
    print("  [3] Hard   → 1 to 500  ( 5 attempts)")

    while True:
        choice = input("\n  Enter choice (1/2/3): ").strip()
        if choice in DIFFICULTY_LEVELS:
            return DIFFICULTY_LEVELS[choice]
        print("  ⚠  Invalid choice. Please enter 1, 2, or 3.")

def get_guess(min_val, max_val):
    """Prompt user for a valid integer guess within the allowed range."""
    while True:
        try:
            guess = int(input(f"\n  Your guess ({min_val}-{max_val}): "))
            if min_val <= guess <= max_val:
                return guess
            print(f"  ⚠  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ⚠  Invalid input. Enter a whole number.")

def give_hint(guess, secret, attempts_left):
    """Return a directional hint based on the guess vs secret number."""
    diff = abs(secret - guess)

    if guess < secret:
        direction = "📈 Too LOW! Go higher."
    else:
        direction = "📉 Too HIGH! Go lower."

    # Proximity hint
    if diff <= 5:
        proximity = "🔥 Very close!"
    elif diff <= 15:
        proximity = "😐 Getting warmer."
    else:
        proximity = "🧊 Still far away."

    return f"  {direction} {proximity} (Attempts left: {attempts_left})"

def play_round(level, best_score):
    """
    Run a single round of the guessing game.
    Returns the number of attempts taken, or None if the player lost.
    """
    min_val     = level['min']
    max_val     = level['max']
    max_att     = level['max_attempts']
    secret      = random.randint(min_val, max_val)
    attempts    = 0

    print(f"\n  {'='*40}")
    print(f"  🎯 Guess the number between {min_val} and {max_val}!")
    print(f"  You have {max_att} attempts. Good luck!")
    print(f"  {'='*40}")

    while attempts < max_att:
        guess     = get_guess(min_val, max_val)
        attempts += 1

        if guess == secret:
            print(f"\n  🎉 Correct! The number was {secret}.")
            print(f"  ✅ You got it in {attempts} attempt(s)!")

            if best_score is None or attempts < best_score:
                print("  🏆 New best score!")
                best_score = attempts
            else:
                print(f"  🏅 Best score so far: {best_score} attempt(s).")
            return attempts, best_score

        else:
            remaining = max_att - attempts
            if remaining > 0:
                print(give_hint(guess, secret, remaining))
            else:
                print(f"\n  ❌ Out of attempts! The number was {secret}.")

    return None, best_score

def show_score_board(best_score):
    """Display the current best score."""
    print("\n  📊 Score Board")
    print("  " + "-" * 30)
    if best_score is None:
        print("  No wins yet. Keep trying!")
    else:
        print(f"  🏆 Best (lowest) attempts: {best_score}")
    print("  " + "-" * 30)

def ask_replay():
    """Ask the player if they want to play again."""
    while True:
        choice = input("\n  Play again? (yes / no): ").strip().lower()
        if choice in ('yes', 'y'):
            return True
        if choice in ('no', 'n'):
            return False
        print("  ⚠  Please type 'yes' or 'no'.")

# ---------- Main ----------

def main():
    """Main game loop with replay and best-score tracking."""
    print("\n" + "=" * 42)
    print("    🎮 WELCOME TO THE NUMBER GUESSING GAME")
    print("=" * 42)

    best_score = None   # lowest attempts across all winning rounds

    while True:
        level = choose_difficulty()
        result, best_score = play_round(level, best_score)

        show_score_board(best_score)

        if not ask_replay():
            print("\n  👋 Thanks for playing! Goodbye!\n")
            break

if __name__ == "__main__":
    main()