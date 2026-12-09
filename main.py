# Step 14 – Create the Main Menu
from game_system import view_progress, solve_current_puzzle, view_attempts

def main():
    while True:
        print("\n====================================")
        print("     PISAY MYSTERY ESCAPE ROOM")
        print("====================================")
        print("1. View Puzzle Progress")
        print("2. Solve Current Puzzle")
        print("3. View Incorrect Attempts")
        print("4. Exit Game")
        print("====================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_progress()
        elif choice == "2":
            solve_current_puzzle()
        elif choice == "3":
            view_attempts()
        elif choice == "4":
            print("\nBye Bye! Thank you for playing! :]")
            break
        else:
            print("\nInvalid input. Please select 1, 2, 3, or 4!")

main()