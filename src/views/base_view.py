# src/views/base_view.py
"""
Abstrakti bazinė klasė visiems žaidimo ekranams.
Demonstruoja abstrakcijos ir paveldėjimo principus.
"""
from abc import ABC, abstractmethod

import pygame


class BaseView(ABC):
    """
    Abstrakti bazė visiems vaizdams (ekranams).

    Kiekvienas konkretus vaizdas (MenuView, GameView, ResultView) privalo
    realizuoti draw() ir handle_event() metodus. Tai leidžia kontroleriui
    naudoti polimorfizmą — kviesti tuos pačius metodus skirtinguose vaizduose.
    """

    @abstractmethod
    def draw(self) -> None:
        """Piešia ekraną. Kiekvienas vaizdas realizuoja savitaip."""
        ...

    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> str | None:
        """
        Apdoroja Pygame įvykį.
        Grąžina signalo eilutę (pvz. temos pavadinimą, 'won', 'replay')
        arba None, jei jokio veiksmo nereikia.
        """
        ...
