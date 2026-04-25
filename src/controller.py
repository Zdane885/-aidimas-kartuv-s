# src/controller.py
"""
GameController: jungia modelius ir vaizdus, valdo žaidimo ekranų seką
ir išsaugo/krauna taškus iš JSON failo.
"""
import datetime
import json
import sys
from pathlib import Path

import pygame

from src.models.game import Game
from src.models.player import Player
from src.models.word_manager import WordManager
from src.views.base_view import BaseView
from src.views.game_view import GameView
from src.views.menu_view import MenuView
from src.views.result_view import ResultView
from src.views.screen import Screen

SCORES_PATH = Path("data/scores.json")


class GameController:
    """
    Valdo žaidimo būsenų mašiną: MENU → PLAYING → RESULT → MENU.
    Kiekvienas žaidimas sukuria naują Player ir Game objektą.
    """

    def __init__(self) -> None:
        self.screen = Screen()
        self.word_manager = WordManager(Path("data/words.json"))
        self.player = Player()
        self.game: Game | None = None
        self.scores: list[dict] = self._load_scores()

        # Vaizdai inicializuojami prieš pirmą naudojimą
        self._menu_view = MenuView(self.screen, self.word_manager.get_topics(), self.scores)
        self._game_view: GameView | None = None
        self._result_view: ResultView | None = None

        self._active_view: BaseView = self._menu_view
        self._state: str = "menu"  # "menu" | "playing" | "result"

    # ── Taškų I/O ─────────────────────────────────────────────

    @staticmethod
    def _load_scores() -> list[dict]:
        """Krauna taškus iš JSON failo. Grąžina tuščią sąrašą jei failo nėra."""
        if not SCORES_PATH.exists():
            return []
        with open(SCORES_PATH, encoding="utf-8") as f:
            return json.load(f)

    def _save_scores(self, points: int) -> None:
        """Išsaugo naują rezultatą ir surikiuoja pagal taškus mažėjimo tvarka."""
        entry = {
            "vardas": self.player.name,
            "taškai": points,
            "data": datetime.date.today().isoformat(),
        }
        self.scores.append(entry)
        self.scores.sort(key=lambda x: x["taškai"], reverse=True)
        self.scores = self.scores[:100]  # Išsaugome tik top-100 rezultatų
        SCORES_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(SCORES_PATH, "w", encoding="utf-8") as f:
            json.dump(self.scores, f, ensure_ascii=False, indent=2)

    # ── Būsenų perėjimai ───────────────────────────────────────

    def _start_game(self, topic: str) -> None:
        """Pradeda naują žaidimą su pasirinkta tema."""
        word = self.word_manager.get_word(topic)
        self.player.reset()  # Išvalo tik einamojo žaidimo būseną, išsaugo taškus
        game = Game(word, self.player)
        self.game = game
        game_view = GameView(self.screen, game)
        self._game_view = game_view
        self._active_view = game_view  # polimorfinis nustatymas
        self._state = "playing"

    def _go_to_result(self) -> None:
        """Pereina į rezultatų ekraną, išsaugo taškus."""
        assert self.game is not None
        score = self.game.get_score()
        self.player.add_score(score)  # pridedame prieš rodant ResultView
        self._save_scores(score)
        result_view = ResultView(self.screen, self.game)
        self._result_view = result_view
        self._active_view = result_view  # polimorfinis nustatymas
        self._state = "result"

    def _go_to_menu(self) -> None:
        """Grįžta į meniu, perkrauna taškų lentelę."""
        self.scores = self._load_scores()
        self._menu_view = MenuView(self.screen, self.word_manager.get_topics(), self.scores)
        self._active_view = self._menu_view  # polimorfinis nustatymas
        self._state = "menu"

    # ── Pagrindinis ciklas ─────────────────────────────────────

    def run(self) -> None:
        """Paleidžia pagrindinį žaidimo ciklą."""
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if self._state == "menu":
                    topic = self._menu_view.handle_event(event)
                    if topic:
                        self._start_game(topic)

                elif self._state == "playing":
                    assert self._game_view is not None
                    signal = self._game_view.handle_event(event)
                    if signal in ("won", "lost"):
                        self._go_to_result()

                elif self._state == "result":
                    assert self._result_view is not None
                    signal = self._result_view.handle_event(event)
                    if signal == "replay":
                        self._go_to_menu()
                    elif signal == "quit":
                        pygame.quit()
                        sys.exit()

            # Piešiame aktyvų vaizdą — polimorfizmas: tas pats draw() kviečiamas
            # skirtinguose vaizduose (MenuView, GameView, ResultView)
            self._active_view.draw()

            self.screen.tick(60)
