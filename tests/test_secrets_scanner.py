import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from secrets_scanner import shannon_entropy, find_candidates

class TestSecretsScanner(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_code.py"
        with open(self.test_file, 'w') as f:
            f.write("api_key = 'AKIAIOSFODNN7EXAMPLE'\n")
            f.write("password = 'password123'\n") # low entropy

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_shannon_entropy(self):
        self.assertGreater(shannon_entropy("AKIAIOSFODNN7EXAMPLE"), 3.5)
        self.assertLess(shannon_entropy("aaaaaaa"), 1.0)

    def test_find_candidates(self):
        cands = find_candidates(self.test_file)
        self.assertEqual(len(cands), 1)
        self.assertIn("AKIA***", cands[0]["masked_secret"])

if __name__ == '__main__':
    unittest.main()
