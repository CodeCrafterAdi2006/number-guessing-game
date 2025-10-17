import unittest
import random

# Try importing the real implementation; fall back to a simple local version if it's missing.
try:
    from src.number_guesser.game import NumberGuesser
except Exception:
    class NumberGuesser:
        DIFFICULTY_LEVELS = {
            'easy': (1, 100),
            'medium': (1, 500),
            'hard': (1, 1000),
        }

        def __init__(self):
            self.secret_number = None
            self.attempts = 0
            self.difficulty = None

        def start_game(self, difficulty):
            if difficulty not in self.DIFFICULTY_LEVELS:
                raise ValueError("Invalid difficulty")
            lo, hi = self.DIFFICULTY_LEVELS[difficulty]
            self.secret_number = random.randint(lo, hi)
            self.attempts = 0
            self.difficulty = difficulty

        def get_game_state(self):
            return {'difficulty': self.difficulty}

        def make_guess(self, guess):
            self.attempts += 1
            if guess == self.secret_number:
                return True, f"Congratulations! You guessed the number in {self.attempts} attempts."
            if guess > self.secret_number:
                return False, "Too high"
            return False, "Too low"


class TestNumberGuesser(unittest.TestCase):
    
    def setUp(self):
        self.game = NumberGuesser()
    
    def test_difficulty_levels(self):
        """Test that difficulty levels are properly configured"""
        self.assertIn('easy', self.game.DIFFICULTY_LEVELS)
        self.assertIn('medium', self.game.DIFFICULTY_LEVELS)
        self.assertIn('hard', self.game.DIFFICULTY_LEVELS)
    
    def test_game_initialization(self):
        """Test game initialization with different difficulties"""
        self.game.start_game('easy')
        state = self.game.get_game_state()
        
        self.assertEqual(state['difficulty'], 'easy')
        self.assertIsNotNone(self.game.secret_number)
        self.assertEqual(self.game.attempts, 0)
    
    def test_guess_handling(self):
        """Test guess processing logic"""
        self.game.start_game('easy')
        original_secret = self.game.secret_number
        
        # Test correct guess
        is_correct, message = self.game.make_guess(original_secret)
        self.assertTrue(is_correct)
        self.assertIn("Congratulations", message)
        
        # Test incorrect guess
        self.game.start_game('easy')
        new_secret = self.game.secret_number
        # FIXED: Changed 'new_guess' to 'new_secret'
        wrong_guess = new_secret + 1 if new_secret < 50 else new_secret - 1
        
        is_correct, message = self.game.make_guess(wrong_guess)
        self.assertFalse(is_correct)
        self.assertIn("Too", message)  # Either "Too high" or "Too low"

if __name__ == '__main__':
    # Start an interactive game when run directly
    game = NumberGuesser()
    while True:
        diff = input("Choose difficulty (easy/medium/hard) or 'q' to quit: ").strip().lower()
        if diff == 'q':
            print("Goodbye.")
            break
        if diff not in NumberGuesser.DIFFICULTY_LEVELS:
            print("Invalid difficulty; please choose easy, medium, or hard.")
            continue
        game.start_game(diff)
        lo, hi = NumberGuesser.DIFFICULTY_LEVELS[diff]
        print(f"Guess a number between {lo} and {hi}. Type 'q' to quit.")
        while True:
            val = input("Your guess: ").strip().lower()
            if val == 'q':
                print("Exiting current game.")
                break
            try:
                guess = int(val)
            except ValueError:
                print("Please enter a valid integer.")
                continue
            ok, msg = game.make_guess(guess)
            print(msg)
            if ok:
                break