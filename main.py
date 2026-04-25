"""Pakabintas — Hangman žaidimas lietuvių kalba. Paleidimo taškas."""
from src.controller import GameController


def main() -> None:
    controller = GameController()
    controller.run()


if __name__ == "__main__":
    main()
