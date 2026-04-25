class Player:
    """Saugo žaidėjo būseną: spėtas raides, bandytus žodžius ir taškus."""

    def __init__(self, name: str = "Žaidėjas") -> None:
        self.name = name
        self.total_score: int = 0
        self.guessed_letters: set[str] = set()
        self.tried_words: list[str] = []

    def guess_letter(self, letter: str) -> bool:
        """
        Registruoja raidės spėjimą.
        Grąžina True jei raidė nauja, False jei jau buvo bandyta.
        """
        letter = letter.lower()
        if letter in self.guessed_letters:
            return False
        self.guessed_letters.add(letter)
        return True

    def guess_word(self, word: str) -> bool:
        """
        Registruoja žodžio spėjimą.
        Grąžina True jei žodis naujas, False jei jau buvo bandytas.
        """
        word = word.lower()
        if word in self.tried_words:
            return False
        self.tried_words.append(word)
        return True

    def add_score(self, points: int) -> None:
        """Prideda taškus prie bendro rezultato."""
        self.total_score += points

    def reset(self) -> None:
        """Išvalo vieno žaidimo būseną, bet išsaugo bendrus taškus."""
        self.guessed_letters = set()
        self.tried_words = []
