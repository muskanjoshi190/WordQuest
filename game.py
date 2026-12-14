"""Number guessing game logic."""
import random

def create_game(low=1, high=100, max_attempts=7, rng=None):
    rng = rng or random
    return {'secret': rng.randint(low, high), 'low': low, 'high': high,
            'max_attempts': max_attempts, 'attempts': 0, 'finished': False}

def submit_guess(state, guess):
    if state['finished']:
        raise ValueError('This game has already finished.')
    if isinstance(guess, bool) or not isinstance(guess, int):
        raise ValueError('Guess must be a whole number.')
    if not state['low'] <= guess <= state['high']:
        raise ValueError(f"Enter a number from {state['low']} to {state['high']}.")
    state['attempts'] += 1
    if guess == state['secret']:
        state['finished'] = True
        return 'correct', True
    if state['attempts'] >= state['max_attempts']:
        state['finished'] = True
        return 'lost', True
    return ('high' if guess > state['secret'] else 'low'), False

def calculate_score(max_attempts, attempts):
    return max(0, 100 - max(0, attempts - 1) * 10)
