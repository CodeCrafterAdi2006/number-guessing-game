import unittest
from src.number_guesser.game import NumberGuesser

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
        wrong_guess = new_secret + 1 if new_guess < 50 else new_secret - 1
        
        is_correct, message = self.game.make_guess(wrong_guess)
        self.assertFalse(is_correct)
        self.assertIn("Too", message)  # Either "Too high" or "Too low"

if __name__ == '__main__':
    unittest.main()