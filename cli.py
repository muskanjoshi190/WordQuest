"""Menu-driven command-line interface for WordQuest."""
from game import create_game, submit_guess, calculate_score
from word_counter import count_words

def play_game():
    state=create_game(); print('\nI am thinking of a number from 1 to 100. You have 7 attempts.')
    while not state['finished']:
        raw=input('Your guess: ').strip()
        try:
            guess=int(raw)
            if not 1<=guess<=100: raise ValueError
        except ValueError: print('Please enter a whole number from 1 to 100.'); continue
        result,_=submit_guess(state,guess)
        if result=='correct': print(f'Correct! Score: {calculate_score(7,state["attempts"])}/100')
        elif result=='high': print('Too high. Try again!')
        elif result=='low': print('Too low. Try again!')
        else: print(f'No attempts left. The number was {state["secret"]}.')

def run():
    while True:
        print('\n'+'='*46+'\n                 WORDQUEST\n       Number Guessing & Word Counter\n'+'='*46+'\n1. Play Number Guessing Game\n2. Analyze a text file\n3. Quit')
        choice=input('Choose an option (1-3): ').strip()
        if choice=='1': play_game()
        elif choice=='2':
            path=input('Enter text file path: ').strip().strip('"')
            try:
                r=count_words(path); print(f'\nTotal words: {r["total_words"]}\nUnique words: {r["unique_words"]}\n\nTop 10 words')
                for word,n in r['top_words']: print(f'{word:<17}{n:>5}')
            except (FileNotFoundError,ValueError,OSError) as e: print(e)
        elif choice=='3': print('Thanks for using WordQuest. Goodbye!'); break
        else: print('Please choose 1, 2 or 3.')
if __name__=='__main__': run()
