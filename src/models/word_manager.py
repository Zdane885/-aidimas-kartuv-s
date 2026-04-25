import json
import random
from pathlib import Path


class WordManager:
    """Valdo žodžių duomenų bazę — krauna iš JSON ir parenka atsitiktinius žodžius."""

    def __init__(self, data_path: str | Path) -> None:
        self._path = Path(data_path)
        with open(self._path, encoding="utf-8") as f:
            self._data: dict[str, list[str]] = json.load(f)

    def get_topics(self) -> list[str]:
        """Grąžina visų temų sąrašą."""
        return list(self._data.keys())

    def get_word(self, topic: str) -> str:
        """Grąžina atsitiktinį žodį iš nurodytos temos. Kelia KeyError jei tema nežinoma."""
        return random.choice(self._data[topic])
