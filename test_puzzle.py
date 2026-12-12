import unittest

from logic import Not, model_check
from puzzle import (
    AKnave,
    AKnight,
    BKnave,
    BKnight,
    CKnave,
    CKnight,
    knowledge0,
    knowledge1,
    knowledge2,
    knowledge3,
)

ALL_SYMBOLS = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]


class TestKnightsAndKnaves(unittest.TestCase):
    def assert_entails_only(self, knowledge, expected_symbols):
        """Verify the knowledge base entails expected symbols and is consistent."""
        # Ensure the knowledge base is satisfiable (not a contradiction)
        for symbol in expected_symbols:
            self.assertFalse(
                model_check(knowledge, Not(symbol)),
                f"Knowledge base contradicts {symbol}",
            )

        entailed = {
            symbol for symbol in ALL_SYMBOLS if model_check(knowledge, symbol)
        }
        self.assertEqual(entailed, set(expected_symbols))

    def test_puzzle_0(self):
        self.assert_entails_only(knowledge0, [AKnave])

    def test_puzzle_1(self):
        self.assert_entails_only(knowledge1, [AKnave, BKnight])

    def test_puzzle_2(self):
        self.assert_entails_only(knowledge2, [AKnave, BKnight])

    def test_puzzle_3(self):
        self.assert_entails_only(knowledge3, [AKnight, BKnave, CKnight])


if __name__ == "__main__":
    unittest.main()