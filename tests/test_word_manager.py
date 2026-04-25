# tests/test_word_manager.py
"""WordManager modelio testai."""
import json
import os
import tempfile
import unittest
from pathlib import Path

from src.models.word_manager import WordManager


class TestWordManager(unittest.TestCase):
    """WordManager klasės vienetų testai."""

    def setUp(self) -> None:
        """Sukuria laikiną words.json failą kiekvienam testui."""
        self.tmp_dir = tempfile.mkdtemp()
        data = {
            "maistas": ["obuolys", "bulvė", "morkė"],
            "gyvūnai": ["katė", "šuo", "arklys"],
        }
        self.words_file = Path(self.tmp_dir) / "words.json"
        self.words_file.write_text(
            json.dumps(data, ensure_ascii=False), encoding="utf-8"
        )
        self.wm = WordManager(self.words_file)

    def test_get_topics_returns_all_topics(self) -> None:
        self.assertEqual(set(self.wm.get_topics()), {"maistas", "gyvūnai"})

    def test_get_word_returns_word_from_correct_topic(self) -> None:
        word = self.wm.get_word("maistas")
        self.assertIn(word, ["obuolys", "bulvė", "morkė"])

    def test_get_word_unknown_topic_raises_key_error(self) -> None:
        with self.assertRaises(KeyError):
            self.wm.get_word("šalys")


if __name__ == "__main__":
    unittest.main()
