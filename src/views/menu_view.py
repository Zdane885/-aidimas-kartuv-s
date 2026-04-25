# src/views/menu_view.py
"""
Pagrindinis meniu: temos pasirinkimas ir geriausių rezultatų lentelė.
"""
import pygame

from src.views.base_view import BaseView
from src.views.screen import Screen, Button, TEXT, ACCENT, SUBTEXT, WIDTH


class MenuView(BaseView):
    """
    Rodo žaidimo pavadinimą, temų mygtukus ir top-5 taškų lentelę.
    handle_event() grąžina temos pavadinimą kai žaidėjas pasirenka, kitu atveju None.
    """

    def __init__(
        self, screen: Screen, topics: list[str], scores: list[dict]
    ) -> None:
        self.screen = screen
        self.topics = topics
        self.scores = scores
        self._build_buttons()

    def _build_buttons(self) -> None:
        """Sukuria mygtukus pagal temų sąrašą."""
        self.topic_buttons: list[tuple[str, Button]] = []
        for i, topic in enumerate(self.topics):
            rect = (250, 230 + i * 70, 300, 50)
            btn = Button(rect, topic.capitalize(), self.screen.font_mid)
            self.topic_buttons.append((topic, btn))

    def draw(self) -> None:
        s = self.screen
        s.fill()

        # Pavadinimas
        s.draw_text("KARTUVĖS", s.font_title, ACCENT, WIDTH // 2, 80, center=True)
        s.draw_text("Pasirinkite temą:", s.font_mid, TEXT, WIDTH // 2, 180, center=True)

        # Temų mygtukai
        for _, btn in self.topic_buttons:
            btn.draw(s.surface)

        # Taškų lentelė
        top_y = 430
        s.draw_text("Geriausi rezultatai", s.font_small, SUBTEXT, WIDTH // 2, top_y, center=True)
        if self.scores:
            for i, entry in enumerate(self.scores[:5]):
                line = f"{i + 1}. {entry['vardas']}: {entry['taškai']} taškų  ({entry['data']})"
                s.draw_text(line, s.font_small, TEXT, WIDTH // 2, top_y + 28 + i * 26, center=True)
        else:
            s.draw_text("Rezultatų dar nėra.", s.font_small, SUBTEXT, WIDTH // 2, top_y + 28, center=True)

        s.flip()

    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Grąžina temos pavadinimą jei žaidėjas paspaudė temą, kitu atveju None."""
        for topic, btn in self.topic_buttons:
            if btn.is_clicked(event):
                return topic
        return None
