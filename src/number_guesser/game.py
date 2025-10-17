import random
import time
from typing import Tuple, Optional
from dataclasses import dataclass

@dataclass
class GameResult:
    """Data class to store game results"""
    won: bool
    attempts: int
    secret_number: int
    total_time: float
    difficulty: str

class NumberGuesser:
    """Main game class handling the guessing logic"""

    DIFFICULTY_LEVELS = {
        'easy': (1, 50, 10),
        'medium': (1, 100, 7),
        'hard': (1, 200, 5),
        'expert': (1, 500, 4)
    }

    def __init__(self):
        self.secret_number = None
        self.attempts = 0
        self.max_attempts = None
        self.range_min = None
        self.range_max = None
        self.start_time = None
        self.difficulty = None

    def start_game(self, difficulty: str = 'medium')-> None:
        """Initialize a new game with specified difficulty"""
        if difficulty not in self.DIFFICULTY_LEVELS:
            raise ValueError(f"Invalid difficulty. Choose from: {list(self.DIFFICULTY_LEVELS.keys())}")


        self.difficulty = difficulty
        self.range_min, self.range_max, self.max_attempts = self.DIFFICULTY_LEVELS[difficulty]
        self.secret_number = random.randint(self.range_min, self.range_max)
        self.attempts = 0
        self.start_time = time.time()


    def make_guess(self, guess: int) -> Tuple[bool, str]:
        """Process a guess and return (is_correct, hint_message)"""
        if self.secret_number is None:
            raise RuntimeError("Game not started. Call start_game() first.")

        self.attempts += 1

        if guess == self.secret_number:
            return True, "🎉 Congratulations! You guessed it!"
        elif self.attempts >= self.max_attempts:
            return False, f"💀 Game Over! The number was {self.secret_number}"
        elif guess < self.secret_number:
            return False, "📈 Too low! Try a higher number."
        else:
            return False, "📉 Too high! Try a lower number."
        

    def get_game_state(self) -> dict:
        """Return current game state"""

        return{
            'attempts': self.attempts,
            'max_attempts': self.max_attempts,
            'range': (self.range_min, self.range_max),
            'difficulty': self.difficulty
        }    
    
    def get_remaining_attempts(self)-> int:
        """Get remaining attempts"""
        return self.max_attempts - self.attempts
    

    def end_game(self, won: bool) -> GameResult:
        """End the game return results"""
        total_time = time.time() - self.start_time if self.start_time else 0
        return GameResult(
            won=won,
            attempts=self.attempts,
            secret_number=self.secret_number,
            total_time=total_time,
            difficulty=self.difficulty
        )