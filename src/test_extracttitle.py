import unittest
from extracttitle import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_extract_title_with_whitespace(self):
        self.assertEqual(extract_title("#   Hello World   "), "Hello World")

    def test_extract_title_multiline(self):
        md = "Some intro text\n\n# The Real Title\n\nMore text"
        self.assertEqual(extract_title(md), "The Real Title")

    def test_no_title_raises(self):
        with self.assertRaises(ValueError):
            extract_title("No heading here")


if __name__ == "__main__":
    unittest.main()
