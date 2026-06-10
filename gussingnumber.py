import random


def get_user_guess():
    while True:
        try:
            guess = int(input("Enter a number between 1 and 100: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if 1 <= guess <= 100:
            return guess

        print("Invalid input. Please enter a number between 1 and 100.")


def show_ad():
    print("\n=== Advertisement ===")
    print("Play our premium guessing game pack for extra fun!")
    print("Get more challenges, hints, and rewards next round.")
    print("=====================")


def play_round():
    computer_guess = random.randint(1, 100)
    user_guess = get_user_guess()

    if user_guess == computer_guess:
        print("You have chosen the right one!\n")
    else:
        print("You have chosen a different number than the computer.")
        print(f"Computer chose: {computer_guess}\n")


def main():
    while True:
        play_round()
        show_ad()

        answer = input("Press Enter to play again, or type 'quit' to exit: ").strip().lower()
        if answer in ("quit", "q", "exit"):
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
