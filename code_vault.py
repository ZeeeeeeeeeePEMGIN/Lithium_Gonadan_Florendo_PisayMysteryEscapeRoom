# Step 7 – Develop the Final Security Lock!
from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", "5152")

    def display_puzzle(self):
        print("\n===== FINAL SECURITY LOCK =====")
        print("Combine the following clues:")
        print("1. Number of letters in the decoded\nmessage from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")
        print("\nEnter the final four-digit code.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        answer = str(user_answer).strip()

        if not self.is_correct(answer):
            self.record_attempt()
            return False

        if self.is_correct(answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False