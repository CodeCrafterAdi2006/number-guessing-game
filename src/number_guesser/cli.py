import sys
import argparse
from typing import List
from .game import NumberGuesser, GameResult

class NumberGuesserCLI:

    def __init__(self):
        self.game = NumberGuesser()
        self.stats = {
            'games_played': 0,
            'games_won': 0,
            total_attempts: 0,
            'best_score': float('inf')
        }

    def display_welcome(self) -> None:
        """Display welcome message and game rules"""
        print("🎯 Welcome to the Number Guessing Game!")
        print("=" * 50)
        print("I'm thinking of a number between certain ranges.")
        print("You need to guess it within limited attempts!")
        print("=" * 50)


    def display_difficulty_options(self)-> None:
        """Display available difficulty levels"""
        print("\n📊 Difficulty Levels:")   
        for level, (min_val, max_val, attempts) in self.game.DIFFICULTY_LEVELS.items():
            print(f" {level.capitalize():<6}: Range {min_val}-{max_val}, {attempts} attempts")

    def get_difficulty(self) -> str:
        """Get difficulty choice from user"""
        while True:
            self.display_difficulty_options()
            choice = input("\nChoose difficulty (easy/medium/hard/expert)").lower().strip()

            if choice in self.game.DIFFICULTY_LEVELS:
                return choice
            print("❌ Invalid choice. Please select a valid difficulty level.")       

    def get_guess(self, range_min: int, range_max: int) -> int: 
        """Get and validate user's guess"""
        while True:
            try:
                guess = input(f"\n🎲 Enter your guess ({range_min}-{range_max}): ").strip()
                guess_num = int(guess)
                if range_min <= guess_num <= range_max:
                    return guess_num
                else:
                    print(f"❌ Please enter a number between {range_min} and {range_max}")


            except ValueError:
                print("❌ Please enter a valid number!")

    def play_round(self) -> bool:
        """Play a single round of the game"""
        difficulty = self.get_difficulty()
        self.game.start_game(difficulty)
        state = self.game.get_game_state()

        print(f"\n🎮 Starting {difficulty.capitalize()} game!")
        print(f"🤔 I'm thinking of a number between {state['range'][0]} and {state['range'][1]}")
        print(f"💡 You have {state['max_attempts']} attempts to guess it!")

        while True:
            self.display_game_state(state)
            guess = self.get_guess(state['range'][0], state['range'][1])

            is_correct, message = self.game.make_guess(guess)
            print(f"\n{'✅' if is_correct else '❌'} {message}")

            if is_correct or self.game.get_remaining_attempts() == 0:
                result =self.game.end_game(is_correct)
                self.display_result(result)
                self.update_stats(result)
                return is_correct
            

    def display_result(self, result: GameResult) -> None:
        """Display game results"""
        print("\n" + "=" * 50)
        if result.won:
            print(f"🎉 YOU WON!")
            print(f"🏆 Number of attempts: {result.attempts}")
            print(f"⏱️  Time taken: {result.total_time:.2f} seconds")
        else:
            print(f"💀 GAME OVER")
            print(f"🔢 The number was: {result.secret_number}")
        print("=" * 50)


    def update_stats(self, result: GameResult) -> None:
        self.stats['games_played'] += 1
        if result.won:
            self.stats['games_won'] += 1
            self.stats['total_attempts'] += result.attempts
            if result.won:
                self.stats['games_won'] += 1
                self.stats['total_attemps'] += result.attempts
                if result.attempts < self.stats['best_score']:
                    self.stats['best_score'] = result.attempts

    def display_stats(self) -> None:
        """Display overall statistics"""
        print("\n📈 GAME STATISTICS")
        print("=" * 30)
        print(f"Games Played: {self.stats['games_played']}")
        if self.stats['games_played'] > 0:
            win_rate = (self.stats['games_won'] / self.stats['games_played']) * 100
            print(f"Games Won: {self.stats['games_won']} ({win_rate:.1f}%)")
            if self.stats['games_won'] > 0:
                avg_attempts = self.stats['total_attempts'] / self.stats['games_won']
                print(f"Average Attempts (when won): {avg_attempts:.1f}")
                print(f"Best Score: {self.stats['best_score']} attempts")

    def ask_play_again(self) -> bool:
        """Ask user if they want to play again"""
        while True:
            choice = input("\n🔄 Would you like to play again? (y/n): ").lower().strip()
            if choice in ['y', 'yes']:
                return True
            elif choice in ['n', 'no']:
                return False
            else:
                print("❌ Please enter 'y' for yes or 'n' for no")

    def run(self) -> None:
        """Main Game loop"""
        self.display_welcome()

        try:
            while True:
                self.play_round()
                self.display_stats()

                if not self.ask_play_again():
                    print("\n👋 Thanks for playing! Goodbye!")
                    break
                print("n" + "=" * 50)
                print("🔄 Starting a new game!")
                print("=" * 50)

        except KeyboardInterrupt:
            print("\n\n👋 Game interrupted. Thanks for playing!")
        except Exception as e:
            print(f"\n💥 An error occurred: {e}")          


    def run(self) -> None:
        """Main  game loop"""
        self.display_welcome()

        try:
            while True:
                self.play_round()
                self.display_stats()

                if not self.ask_play_again():
                    print("\n👋 Thanks for playing! Goodbye!")
                    break

                print("\n" + "=" * 50)
                print("🔄 Starting a new game!")
                print("=" * 50)

        except KeyboardInterrupt:
            print("\n\n👋 Game interrupted. Thanks for playing!")

        except Exception as e:
            print(f"\n💥 An error occurred: {e}")


def main():
    """Entry point for the CLI application"""
    parser = argparse.ArgumentParser(description='Number Guessing Game')
    parser.add_argument('--version', action='store_true', help='Show version information')

    args = parser.parse_args()


    if args.version:
        print("Number Guessing Game v1.0.0")
        return


    cli = NumberGuesserCLI()
    cli.run()

if __name__ == "__main__":
    main()                          

                              


