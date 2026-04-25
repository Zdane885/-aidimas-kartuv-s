from src.models.player import Player


class Game:
    """Valdo vieno žaidimo logiką ir būseną."""

    MAX_ERRORS = 6

    def __init__(self, word: str, player: Player) -> None:
        self.word: str = word.lower()
        self.player: Player = player
        self.errors: int = 0
        self.status: str = "playing"  # "playing" | "won" | "lost"

    def get_display_word(self) -> str:
        """
        Grąžina žodį su neatspėtomis raidėmis pakeistomis '_'.
        Pvz.: "k _ _ _" kai atspėta tik 'k'.
        """
        return " ".join(
            ch if ch in self.player.guessed_letters else "_"
            for ch in self.word
        )

    def submit_letter(self, letter: str) -> bool:
        """
        Apdoroja raidės spėjimą.
        Grąžina True jei raidė nauja IR yra žodyje.
        Grąžina False jei jau bandyta (klaida neskaičiuojama) arba raidės nėra žodyje.
        """
        if self.status != "playing":
            return False
        letter = letter.lower()
        is_new = self.player.guess_letter(letter)
        if not is_new:
            return False  # dublikatas — nedarome nieko

        if letter in self.word:
            # Patikriname, ar atspėtas visas žodis
            if all(ch in self.player.guessed_letters for ch in self.word):
                self.status = "won"
            return True
        else:
            self.errors += 1
            if self.errors >= self.MAX_ERRORS:
                self.status = "lost"
            return False

    def submit_word(self, word: str) -> bool:
        """
        Apdoroja viso žodžio spėjimą.
        Grąžina True jei žodis teisingas.
        Grąžina False jei žodis jau bandytas arba neteisingas.
        """
        if self.status != "playing":
            return False
        word = word.lower()
        is_new = self.player.guess_word(word)
        if not is_new:
            return False  # dublikatas

        if word == self.word:
            # Atskleidžiame visas raides
            for ch in self.word:
                self.player.guessed_letters.add(ch)
            self.status = "won"
            return True
        else:
            self.errors += 1
            if self.errors >= self.MAX_ERRORS:
                self.status = "lost"
            return False

    def is_won(self) -> bool:
        return self.status == "won"

    def is_lost(self) -> bool:
        return self.status == "lost"

    def get_score(self) -> int:
        """
        Skaičiuoja taškus: (MAX_ERRORS - klaidos) * 10 + 40.
        Pralaimėjus grąžina 0.
        """
        if not self.is_won():
            return 0
        return (self.MAX_ERRORS - self.errors) * 10 + 40
