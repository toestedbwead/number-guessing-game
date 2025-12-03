# Number Guessing Game

A CLI-based number guessing game where you try to guess a randomly generated number within a limited number of attempts. Built with Python using professional practices including OOP, modular structure, and git workflows.

## How to Play

1. The computer generates a random number between 1 and 100
2. Select your difficulty level (Easy, Medium, or Hard)
3. Enter your guesses and receive hints
4. Win by guessing correctly before running out of attempts!

## Getting Started

**Run the game:**
```bash
python main.py
```

## Difficulty Levels

- **Easy**: 10 chances to guess
- **Medium**: 5 chances to guess
- **Hard**: 3 chances to guess

## Requirements Met

Welcome message with game rules  
Random number generation (1-100)  
Difficulty selection system  
Input validation and error handling  
Hint system (higher/lower feedback)  
Attempt tracking and display  
Win/lose conditions  

## Sample Gameplay

```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100

Please select the difficulty level:
1. Easy (10 chances)
2. Medium (5 chances)
3. Hard (3 chances)

Enter your choice: 2
Great! You selected medium difficulty.
I'm thinking of a number between 1 and 100. You have 5 chances.

Enter your guess: 50
Too high! Try again.
You have 4 attempts remaining.

Enter your guess: 25
Too low! Try again.
You have 3 attempts remaining.

Enter your guess: 35
Too high! Try again.
You have 2 attempts remaining.

Enter your guess: 30
You win! You finally got it at 4 attempts.
```

## Project Structure

```
number-guessing-game/
├── main.py              # Game orchestrator and entry point
├── game/
│   ├── __init__.py      # Package initializer
│   ├── difficulty.py    # Difficulty configuration
│   ├── engine.py        # Game logic (GameEngine class)
│   └── ui.py            # User interface functions
├── .gitignore
└── README.md
```

## Technical Implementation

**Object-Oriented Design:**
- `GameEngine` class manages game state and logic
- Separation of concerns across modules
- Clean interfaces between components

**Modular Structure:**
- `difficulty.py` - Configuration for game modes
- `engine.py` - Core game logic (number generation, guess validation)
- `ui.py` - User interaction (input/output, validation)
- `main.py` - Orchestrates all components

**Professional Practices:**
- Input validation with try/except error handling
- Type-consistent return values
- Clear function responsibilities
- Comprehensive docstrings

## Learning Objectives Achieved

This project was built to practice:
- Object-Oriented Programming (classes, objects, methods)
- Git branching and merging workflows
- Professional file organization
- Separation of concerns
- Error handling and input validation
- Modular code design

## Future Enhancements

Potential features for future iterations:
- Play multiple rounds with replay option
- Timer to track solving speed
- High score tracking per difficulty
- Advanced hint system
- Configurable number ranges

## Development Process

Built using feature branch workflow:
1. `feature/difficulty-settings` - Configuration module
2. `feature/user-interface` - UI functions
3. `feature/game-engine` - Core game logic with OOP
4. `feature/main-orchestrator` - Game loop and integration

## Project Status

**Status:** Complete (Core Features)  
**Version:** 1.0  
**Date:** December 3, 2025

---

*Built as part of backend development learning journey - Project #5*
Project is based on: https://roadmap.sh/projects/number-guessing-game
