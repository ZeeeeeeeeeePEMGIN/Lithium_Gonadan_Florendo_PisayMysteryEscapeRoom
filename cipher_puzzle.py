from escape_puzzle import EscapePuzzle

# Step 5 – Develop the Cipher Terminal
class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")

    def display_puzzle(self):
        print("\n\n===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position")
        print("backward in the alphabet.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        answer = str(user_answer).strip().upper()

        if self.is_correct(answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
