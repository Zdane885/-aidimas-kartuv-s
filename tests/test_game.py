# tests/test_game.py
"""Game modelio testai."""
import unittest

from src.models.game import Game
from src.models.player import Player


class TestGame(unittest.TestCase):
    """Game klasės vienetų testai."""

    def setUp(self) -> None:
        """Sukuria naują žaidėją ir žaidimą kiekvienam testui."""
        self.player = Player()
        self.game = Game("katė", self.player)

    def test_display_word_all_hidden(self) -> None:
        self.assertEqual(self.game.get_display_word(), "_ _ _ _")

    def test_display_word_after_correct_guess(self) -> None:
        self.game.submit_letter("k")
        self.assertEqual(self.game.get_display_word(), "k _ _ _")

    def test_correct_letter_returns_true(self) -> None:
        self.assertTrue(self.game.submit_letter("k"))

    def test_wrong_letter_returns_false(self) -> None:
        self.assertFalse(self.game.submit_letter("z"))

    def test_wrong_letter_increments_errors(self) -> None:
        self.game.submit_letter("z")
        self.assertEqual(self.game.errors, 1)

    def test_correct_letter_does_not_increment_errors(self) -> None:
        self.game.submit_letter("k")
        self.assertEqual(self.game.errors, 0)

    def test_duplicate_letter_does_not_increment_errors(self) -> None:
        self.game.submit_letter("z")
        self.game.submit_letter("z")
        self.assertEqual(self.game.errors, 1)

    def test_win_by_guessing_all_letters(self) -> None:
        for ch in "katė":
            self.game.submit_letter(ch)
        self.assertTrue(self.game.is_won())
        self.assertEqual(self.game.status, "won")

    def test_win_by_guessing_whole_word(self) -> None:
        self.assertTrue(self.game.submit_word("katė"))
        self.assertTrue(self.game.is_won())

    def test_wrong_word_increments_errors(self) -> None:
        self.game.submit_word("šuo")
        self.assertEqual(self.game.errors, 1)

    def test_duplicate_word_does_not_increment_errors(self) -> None:
        self.game.submit_word("šuo")
        self.game.submit_word("šuo")
        self.assertEqual(self.game.errors, 1)

    def test_lose_after_six_errors(self) -> None:
        for ch in "zxqwvj":
            self.game.submit_letter(ch)
        self.assertTrue(self.game.is_lost())
        self.assertEqual(self.game.status, "lost")

    def test_score_zero_errors(self) -> None:
        self.game.submit_word("katė")
        self.assertEqual(self.game.get_score(), 100)

    def test_score_three_errors(self) -> None:
        for ch in "zxq":
            self.game.submit_letter(ch)
        self.game.submit_word("katė")
        self.assertEqual(self.game.get_score(), 70)

    def test_score_zero_on_loss(self) -> None:
        for ch in "zxqwvj":
            self.game.submit_letter(ch)
        self.assertEqual(self.game.get_score(), 0)

    def test_word_stored_as_lowercase(self) -> None:
        g = Game("KATĖ", Player())
        self.assertEqual(g.word, "katė")

    def test_no_moves_after_loss(self) -> None:
        for ch in "zxqwvj":
            self.game.submit_letter(ch)
        self.assertTrue(self.game.is_lost())
        self.game.submit_letter("y")
        self.assertEqual(self.game.errors, 6)


if __name__ == "__main__":
    unittest.main()
