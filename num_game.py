import random
import time  # ⏱️ Timer module

# Store best scores
best_scores = {
    "easy": None,
    "medium": None,
    "hard": None
}

def choose_difficulty():
    print("\nSelect Difficulty Level:")
    print("1. Easy (1 to 50)")
    print("2. Medium (1 to 100)")
    print("3. Hard (1 to 200)")

    while True:
        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            return "easy", 50
        elif choice == '2':
            return "medium", 100
        elif choice == '3':
            return "hard", 200
        else:
            print("Invalid choice. Try again!")

def play_game():
    difficulty, max_range = choose_difficulty()
    number = random.randint(1, max_range)
    attempts = 0

    print(f"\nI have selected a number between 1 and {max_range}. Try to guess it!")

    start_time = time.time()  # ⏱️ Start timer

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < number:
                print("Too low! Try again.")
            elif guess > number:
                print("Too high! Try again.")
            else:
                end_time = time.time()  # ⏱️ End timer
                total_time = round(end_time - start_time, 2)

                print(f"\n🎉 Correct! You guessed the number in {attempts} attempts.")
                print(f"⏱️ Time taken: {total_time} seconds")

                # Update best score
                if best_scores[difficulty] is None or attempts < best_scores[difficulty]:
                    best_scores[difficulty] = attempts
                    print("🏆 New Best Score!")

                print(f"Best Score ({difficulty}): {best_scores[difficulty]}")
                break

        except ValueError:
            print("Please enter a valid number!")

def main():
    print("🎮 Welcome to Number Guessing Game with Timer!")

    while True:
        play_game()

        replay = input("\nDo you want to play again? (yes/no): ").lower()
        if replay != "yes":
            print("\nThanks for playing! 👋")
            break

# Run the game
main()