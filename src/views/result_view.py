# src/views/result_view.py
"""
Rezultatų ekranas: rodo laimėjimą/pralaimėjimą, taškus ir navigacijos mygtukus.
"""
import pygame

from src.views.base_view import BaseView
from src.models.game import Game
from src.views.screen import (
    Screen, Button,
    TEXT, ACCENT, ERROR_COLOR, SUBTEXT,
    BTN_DANGER, BTN_DANGER_HOVER,
    WIDTH,
)


class ResultView(BaseView):
    """
    Rodomas žaidimui pasibaigus.
    handle_event() grąžina "replay" arba "quit".
    """

    def __init__(self, screen: Screen, game: Game) -> None:
        self.screen = screen
        self.game = game
        self.replay_btn = Button(
            (WIDTH // 2 - 150, 390, 300, 52),
            "Žaisti dar kartą",
            screen.font_mid,
        )
        self.quit_btn = Button(
            (WIDTH // 2 - 150, 460, 300, 52),
            "Išeiti",
            screen.font_mid,
            color=BTN_DANGER,
            hover_color=BTN_DANGER_HOVER,
        )

    def draw(self) -> None:
        s = self.screen
        s.fill()

        # Rezultato pranešimas
        if self.game.is_won():
            s.draw_text("Laimėjai!", s.font_title, ACCENT, WIDTH // 2, 110, center=True)
        else:
            s.draw_text("Pralaimėjai...", s.font_title, ERROR_COLOR, WIDTH // 2, 110, center=True)

        # Atskleistas žodis
        s.draw_text(
            f"Žodis buvo: {self.game.word.upper()}",
            s.font_large, TEXT, WIDTH // 2, 210, center=True,
        )

        # Šio žaidimo taškai
        score = self.game.get_score()
        s.draw_text(
            f"Gauta taškų: {score}",
            s.font_mid, ACCENT, WIDTH // 2, 290, center=True,
        )

        # Bendri taškai (jau pridėti kontroleryje prieš rodant šį ekraną)
        s.draw_text(
            f"Viso taškų: {self.game.player.total_score}",
            s.font_small, SUBTEXT, WIDTH // 2, 335, center=True,
        )

        self.replay_btn.draw(s.surface)
        self.quit_btn.draw(s.surface)
        s.flip()

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Grąžina 'replay' arba 'quit', kitu atveju None."""
        if self.replay_btn.is_clicked(event):
            return "replay"
        if self.quit_btn.is_clicked(event):
            return "quit"
        return None
