from game.difficulty import DIFFICULTIES
from game.engine import GameEngine
from game.ui import (
    welcome_message,
    get_difficulty,
    get_guess,
    display_game_start,
    display_too_high,
    display_too_low,
    display_attempts_left,
    display_win,
    display_lost
)


if __name__ == "__main__":
    # welcome msg
    welcome_message()

    # get user's chosen difficulty
    difficulty = get_difficulty()

    # get the set chances for each difficulty
    chances = DIFFICULTIES[difficulty]["chances"]

    # create game , based on user's chosen difficulty
    game = GameEngine(difficulty)

    # display start of the game
    display_game_start(difficulty, 1,100)

    while not game.is_lost():
        guess = get_guess()

        result = game.check_guess(guess)
        attempts = game.attempts_left
        target_number = game.target_number
        attempts_used = chances - attempts

        if result == "correct":
            display_win(attempts_used)
            break
        elif result == "too_high":
            display_too_high()
        else:
            display_too_low()

        if game.is_lost():
            display_lost(target_number)
            break
        else: 
            display_attempts_left(attempts)
        



