"""UTF-8 text-file word frequency analysis."""
import string
from collections import Counter
from pathlib import Path

def count_words(path):
    try:
        with Path(path).open('r', encoding='utf-8') as file:
            text = file.read().lower()
    except FileNotFoundError:
        raise FileNotFoundError(f'Could not find the file: {path}') from None
    except UnicodeDecodeError:
        raise ValueError('The selected file is not valid UTF-8 text.') from None
    translator = str.maketrans('', '', string.punctuation + '“”‘’—–…')
    words = text.translate(translator).split()
    counts = Counter(words)
    return {'total_words': len(words), 'unique_words': len(counts),
            'frequencies': counts, 'top_words': counts.most_common(10)}
