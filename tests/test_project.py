import tempfile, unittest
from pathlib import Path
from game import submit_guess, calculate_score
from word_counter import count_words

class GameTests(unittest.TestCase):
    def setUp(self): self.state={'secret':42,'low':1,'high':100,'max_attempts':3,'attempts':0,'finished':False}
    def test_low_high_hints(self):
        self.assertEqual(submit_guess(self.state,20),('low',False)); self.assertEqual(submit_guess(self.state,70),('high',False))
    def test_win(self): self.assertEqual(submit_guess(self.state,42),('correct',True))
    def test_attempt_limit(self):
        submit_guess(self.state,1); submit_guess(self.state,2); self.assertEqual(submit_guess(self.state,3),('lost',True))
    def test_invalid_range(self):
        with self.assertRaises(ValueError): submit_guess(self.state,101)
    def test_scoring(self): self.assertEqual(calculate_score(7,1),100); self.assertEqual(calculate_score(7,4),70)

class WordTests(unittest.TestCase):
    def test_case_and_punctuation(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'sample.txt'; p.write_text('Hello, hello! WORLD. world.',encoding='utf-8'); r=count_words(p)
            self.assertEqual(r['total_words'],4); self.assertEqual(r['unique_words'],2); self.assertEqual(r['top_words'][0],('hello',2))
    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'empty.txt'; p.write_text('',encoding='utf-8'); self.assertEqual(count_words(p)['total_words'],0)
    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError): count_words('missing_wordquest_test_file.txt')
if __name__=='__main__': unittest.main()
