'''
Game Engine module for Number Guessing 

Handles core game logic including number generation, guess checking and game state.
'''

import random
from game.difficulty import DIFFICULTIES

class GameEngine:
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.target_number = random.randint(1,100)
        self.attempts_left = DIFFICULTIES[difficulty]["chances"]

    def check_guess(self, guess):
        self.attempts_left -= 1

        if guess == self.target_number:
            return "correct"
        if guess > self.target_number:
            return "too_high"
        if guess < self.target_number:
            return "too_low"

    def is_lost(self):
        return self.attempts_left == 0