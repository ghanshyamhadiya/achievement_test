import unittest

from slugify import slugify


class SlugifyTests(unittest.TestCase):
    def test_lowercases_and_joins_words(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_collapses_punctuation_and_whitespace(self):
        self.assertEqual(slugify("  Hello,  world! "), "hello-world")

    def test_normalizes_accents(self):
        self.assertEqual(slugify("Crème brûlée"), "creme-brulee")

    def test_keeps_digits(self):
        self.assertEqual(slugify("Python 3.12"), "python-3-12")

    def test_handles_empty_input(self):
        self.assertEqual(slugify(""), "")

    def test_handles_input_without_ascii_letters_or_digits(self):
        self.assertEqual(slugify("🍪 !!!"), "")
