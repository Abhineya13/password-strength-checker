import unittest
from password_checker import assess


class PasswordTests(unittest.TestCase):
    def test_empty(self):
        for value in ("", "   "):
            with self.assertRaises(ValueError):
                assess(value)

    def test_common(self):
        self.assertEqual(assess("Password123")[0], "Weak")

    def test_repeated(self):
        self.assertEqual(assess("a" * 20)[0], "Weak")

    def test_short(self):
        self.assertEqual(assess("Ab3!")[0], "Weak")

    def test_predictable(self):
        self.assertEqual(assess("qwerty-blue-mountain")[0], "Moderate")

    def test_long_passphrase(self):
        self.assertEqual(assess("river lantern orbit meadow")[0],
                         "Strong (heuristic)")


if __name__ == "__main__":
    unittest.main()
