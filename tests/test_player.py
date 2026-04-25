# tests/test_player.py
"""Player modelio testai."""
import unittest

from src.models.player import Player


class TestPlayer(unittest.TestCase):
    """Player klasės vienetų testai."""

    def setUp(self) -> None:
        """Sukuria naują žaidėją kiekvienam testui."""
        self.player = Player()

    def test_initial_state(self) -> None:
        self.assertEqual(self.player.name, "Žaidėjas")
        self.assertEqual(self.player.total_score, 0)
        self.assertEqual(len(self.player.guessed_letters), 0)
        self.assertEqual(len(self.player.tried_words), 0)

    def test_guess_letter_new_returns_true(self) -> None:
        self.assertTrue(self.player.guess_letter("a"))

    def test_guess_letter_duplicate_returns_false(self) -> None:
        self.player.guess_letter("a")
        self.assertFalse(self.player.guess_letter("a"))

    def test_guess_letter_stored_as_lowercase(self) -> None:
        self.player.guess_letter("A")
        self.assertIn("a", self.player.guessed_letters)
        self.assertNotIn("A", self.player.guessed_letters)

    def test_guess_word_new_returns_true(self) -> None:
        self.assertTrue(self.player.guess_word("katė"))

    def test_guess_word_duplicate_returns_false(self) -> None:
        self.player.guess_word("katė")
        self.assertFalse(self.player.guess_word("katė"))

    def test_guess_word_stored_as_lowercase(self) -> None:
        self.player.guess_word("KATĖ")
        self.assertIn("katė", self.player.tried_words)

    def test_add_score_accumulates(self) -> None:
        self.player.add_score(70)
        self.player.add_score(30)
        self.assertEqual(self.player.total_score, 100)

    def test_reset_clears_round_state_but_keeps_score(self) -> None:
        self.player.guess_letter("a")
        self.player.guess_word("katė")
        self.player.add_score(70)
        self.player.reset()
        self.assertEqual(len(self.player.guessed_letters), 0)
        self.assertEqual(len(self.player.tried_words), 0)
        self.assertEqual(self.player.total_score, 70)


if __name__ == "__main__":
    unittest.main()
