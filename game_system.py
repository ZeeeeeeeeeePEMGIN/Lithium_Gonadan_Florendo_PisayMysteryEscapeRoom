from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

# Step 8 – Create the Puzzle Objects!!
cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

# Step 9 – Create the Polymorphic Puzzle Function!
def run_puzzle(puzzle):
    try:
        puzzle.display_puzzle()
    except AttributeError:
        display_escape_success()
        return

    user_answer = input("\nEnter your answer: ")

    result = puzzle.check_answer(user_answer)

    if result:
        print("\nCorrect! Puzzle solved! :D")
    else:
        if puzzle.is_locked_out():
            print("\nSECURITY WARNING: Maximum attempts reached!")
            print("This puzzle is now permanently locked for this game. :[")
        elif puzzle.get_status():
            print("\nThis puzzle has already been solved.")
        else:
            remaining = 3 - puzzle.get_attempts()
            print("\nIncorrect answer! Please try again.")
            print(f"Incorrect attempts: {puzzle.get_attempts()}/3")
            print(f"Remaining attempts: {remaining}")

    return result

# Step 10 – Identify the Current Puzzle!
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

# Step 11 – Display Puzzle Progress!
def view_progress():
    print("\n===== PUZZLE PROGRESS =====")

    unsolved = False

    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not unsolved:
            unsolved = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"

        print(f"{index}. {puzzle.puzzle_name} - {status}")

# Step 12 – Display Incorrect Attempt Records!
def view_attempts():
    print("\n===== INCORRECT ATTEMPTS =====")
    total_attempts = 0

    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        print(f"{puzzle.puzzle_name}: {attempts}")
        total_attempts += attempts

    print("----------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")

# Step 13 – Implement the Puzzle-Solving Process
def solve_current_puzzle():
    puzzle = get_current_puzzle()
    solved = run_puzzle(puzzle)

    if puzzle is None:
        display_escape_success()
        return

    if puzzle.is_locked_out():
        print("\nSECURITY LOCKDOWN!!")
        print(f"{puzzle.puzzle_name} has reached its maximum\nnumber of incorrect attempts.")
        print("You cannot continue this game! :[")
        return

    if solved:
        next_puzzle = get_current_puzzle()

        if next_puzzle is None:
            display_escape_success()
        else:
            print(f"\n{next_puzzle.puzzle_name} is now available!")

# EXTRA STEP!: Display function
def display_escape_success():
    print("\n====================================")
    print("         ESCAPE SUCCESSFUL!")
    print("  You have unlocked the laboratory! :D")
    print("====================================")