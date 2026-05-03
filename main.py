from input import get_user_choice
from choice import get_computer_choice
from winner import decide_winner
from display import show_result
from validate import is_valid

def main():
    print("=== Stone Paper Scissors Game ===")

    while True:
        user = get_user_choice()

        if not is_valid(user):
            print("Invalid choice! Try again.")
            continue

        computer = get_computer_choice()
        winner = decide_winner(user, computer)

        show_result(user, computer, winner)

        again = input("Play again? (y/n): ").lower()
        if again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()