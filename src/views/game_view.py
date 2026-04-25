# src/views/game_view.py
"""
Pagrindinis žaidimo ekranas: ASCII hangmanas, paslėptas žodis, įvedimas.
"""
import pygame

from src.views.base_view import BaseView
from src.models.game import Game
from src.views.screen import Screen, TEXT, ACCENT, ERROR_COLOR, SUBTEXT

# 7 hangmano etapai (0 klaidų → 6 klaidų)
HANGMAN_STAGES: list[list[str]] = [
    ["  +---+", "  |   |", "      |", "      |", "      |", " ====="],  # 0
    ["  +---+", "  |   |", "  O   |", "      |", "      |", " ====="],  # 1
    ["  +---+", "  |   |", "  O   |", "  |   |", "      |", " ====="],  # 2
    ["  +---+", "  |   |", "  O   |", " /|   |", "      |", " ====="],  # 3
    ["  +---+", "  |   |", "  O   |", " /|\\  |", "      |", " ====="],  # 4
    ["  +---+", "  |   |", "  O   |", " /|\\  |", " /    |", " ====="],  # 5
    ["  +---+", "  |   |", "  O   |", " /|\\  |", " / \\  |", " ====="],  # 6
]

INPUT_ACTIVE = (60, 60, 90)


class GameView(BaseView):
    """
    Rodo žaidimo būseną ir priima žaidėjo įvestį.
    handle_event() grąžina "won"/"lost" kai žaidimas baigiasi, kitu atveju None.
    """

    def __init__(self, screen: Screen, game: Game) -> None:
        self.screen = screen
        self.game = game
        self.input_text: str = ""
        self.message: str = ""  # grįžtamojo ryšio pranešimas žaidėjui
        self.input_rect = pygame.Rect(250, 440, 300, 42)

    def draw(self) -> None:
        s = self.screen
        s.fill()

        # ── ASCII hangmanas (kairė pusė) ──
        stage = HANGMAN_STAGES[self.game.errors]
        for i, line in enumerate(stage):
            s.draw_text(line, s.font_mid, TEXT, 30, 100 + i * 32)

        # Likę bandymai
        lives_left = self.game.MAX_ERRORS - self.game.errors
        lives_color = ACCENT if lives_left > 2 else ERROR_COLOR
        s.draw_text(f"Liko bandymų: {lives_left}", s.font_small, lives_color, 30, 310)

        # ── Paslėptas žodis (viršuje dešinėje) ──
        display = self.game.get_display_word()
        s.draw_text(display, s.font_large, ACCENT, 530, 120, center=True)

        # ── Neteisingos raidės ──
        wrong_letters = sorted(
            ch for ch in self.game.player.guessed_letters if ch not in self.game.word
        )
        wrong_str = "Neteisingos raidės: " + (", ".join(wrong_letters) if wrong_letters else "—")
        s.draw_text(wrong_str, s.font_small, ERROR_COLOR, 250, 220)

        # ── Bandyti žodžiai (paskutiniai 3, kad neišeitų už ekrano) ──
        if self.game.player.tried_words:
            recent = self.game.player.tried_words[-3:]
            tried_str = "Bandyti žodžiai: " + ", ".join(recent)
            s.draw_text(tried_str, s.font_small, SUBTEXT, 250, 250)

        # ── Įvedimo laukelis ──
        s.draw_text("Įveskite raidę arba žodį (Enter — patvirtinti):", s.font_small, SUBTEXT, 250, 415)
        pygame.draw.rect(s.surface, INPUT_ACTIVE, self.input_rect, border_radius=6)
        pygame.draw.rect(s.surface, ACCENT, self.input_rect, 2, border_radius=6)
        input_surf = s.font_mid.render(self.input_text + "|", True, TEXT)
        s.surface.blit(input_surf, (self.input_rect.x + 8, self.input_rect.y + 9))

        # ── Grįžtamojo ryšio pranešimas ──
        if self.message:
            msg_color = ACCENT if any(w in self.message for w in ("Teisin", "Atspėj")) else ERROR_COLOR
            s.draw_text(self.message, s.font_small, msg_color, 400, 500, center=True)

        s.flip()

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """
        Apdoroja klaviatūros įvestį.
        Grąžina "won" arba "lost" kai žaidimas baigiasi, kitu atveju None.
        """
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                self._submit()
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            elif event.unicode and len(event.unicode) == 1:
                self.input_text += event.unicode

        if self.game.is_won():
            return "won"
        if self.game.is_lost():
            return "lost"
        return None

    def _submit(self) -> None:
        """Apdoroja įvestą tekstą kaip raidę arba žodį."""
        text = self.input_text.strip().lower()
        self.input_text = ""

        if not text:
            return

        if len(text) == 1:
            self._handle_letter(text)
        else:
            self._handle_word(text)

    def _handle_letter(self, letter: str) -> None:
        """Apdoroja vienos raidės spėjimą."""
        # Prieš kviečiant submit_letter, patikriname dublikatą
        if letter in self.game.player.guessed_letters:
            self.message = f"Raidė '{letter.upper()}' jau buvo bandyta!"
            return

        correct = self.game.submit_letter(letter)
        if correct:
            self.message = f"Teisingai! Raidė '{letter.upper()}' yra žodyje."
        else:
            self.message = f"Nėra raidės '{letter.upper()}' žodyje."

    def _handle_word(self, word: str) -> None:
        """Apdoroja viso žodžio spėjimą."""
        if word in self.game.player.tried_words:
            self.message = f"Žodis '{word}' jau buvo bandytas!"
            return

        correct = self.game.submit_word(word)
        if correct:
            self.message = "Teisingai! Atspėjai žodį!"
        else:
            self.message = f"Neteisingai! '{word}' — ne tas žodis."
