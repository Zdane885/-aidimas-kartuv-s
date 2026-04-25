# OOP Coursework Report — Kartuvės (Hangman)

## Table of Contents

1. [Introduction](#1-introduction)
2. [Body / Analysis](#2-body--analysis)
   - [2.1 OOP Pillars](#21-oop-pillars)
   - [2.2 Design Pattern — Singleton](#22-design-pattern--singleton)
   - [2.3 Composition and Aggregation](#23-composition-and-aggregation)
   - [2.4 File Reading and Writing](#24-file-reading-and-writing)
   - [2.5 Testing](#25-testing)
3. [Results and Summary](#3-results-and-summary)
4. [Conclusions](#4-conclusions)

---

## 1. Introduction

### What is this application?

**Kartuvės** is a Lithuanian-language Hangman word-guessing game built with the Pygame library. The player selects a topic (food, animals, or countries), then guesses a hidden word one letter at a time or by entering the full word. The game gives 6 attempts before the character is "hanged". A scoring system awards more points for fewer mistakes, and results are saved between sessions.

### How to run the program

**Requirements:** Python 3.13+, [uv](https://docs.astral.sh/uv/) package manager.

```bash
# Install dependencies
uv sync

# Run the game
uv run python main.py
```

### How to use the program

1. **Menu screen** — click one of the three topic buttons: *Maistas* , *Gyvūnai* , or *Šalys* .
2. **Game screen** — type a single letter or a full word and press **Enter** to guess.
   - A correct letter is revealed in the word.
   - A wrong letter is added to the "wrong letters" list and the hangman progresses.
   - Duplicate guesses are rejected with a message.
3. **Result screen** — shows **„Laimėjai!“** or **“Pralaimėjai...“** , the revealed word, and points earned. Click **"Žaisti dar kartą"** to play again or **"Išeiti"** to quit.

---

## 2. Body / Analysis

### 2.1 OOP Pillars

#### Encapsulation

Encapsulation means bundling data and the methods that operate on it inside a class, while hiding internal details from the outside.

In `Player`, the internal state (`guessed_letters`, `tried_words`, `total_score`) is managed exclusively through methods. No external code can incorrectly modify the set — all access goes through `guess_letter()` and `guess_word()`:

```python
# src/models/player.py
class Player:
    def __init__(self, name: str = "Žaidėjas") -> None:
        self.name = name
        self.total_score: int = 0
        self.guessed_letters: set[str] = set()
        self.tried_words: list[str] = []

    def guess_letter(self, letter: str) -> bool:
        letter = letter.lower()
        if letter in self.guessed_letters:
            return False          # duplicate — caller informed
        self.guessed_letters.add(letter)
        return True
```

Similarly, `GameController` hides its state machine behind private methods (`_start_game`, `_go_to_result`, `_go_to_menu`) and a private `_state` variable. The `run()` method is the only public interface.

#### Abstraction

Abstraction means exposing only the essential interface while hiding implementation details.

`BaseView` is an abstract base class (using Python's `abc.ABC`) that defines the interface all views must implement, without specifying *how* they do it:

```python
# src/views/base_view.py
from abc import ABC, abstractmethod
import pygame

class BaseView(ABC):
    @abstractmethod
    def draw(self) -> None:
        """Piešia ekraną. Kiekvienas vaizdas realizuoja savitaip."""
        ...

    @abstractmethod
    def handle_event(self, event: pygame.event.Event) -> str | None:
        """Apdoroja Pygame įvykį. Grąžina signalą arba None."""
        ...
```

`GameController` works only with the `BaseView` interface — it does not need to know whether it is drawing a menu, game, or result screen.

#### Inheritance

Inheritance allows a class to reuse and extend the behaviour of a parent class.

All three view classes inherit from `BaseView`:

```python
# src/views/menu_view.py
class MenuView(BaseView):
    def draw(self) -> None:          # concrete implementation
        ...
    def handle_event(self, event):   # concrete implementation
        ...

# src/views/game_view.py
class GameView(BaseView):
    ...

# src/views/result_view.py
class ResultView(BaseView):
    ...
```

By inheriting from `BaseView`, each view *must* provide `draw()` and `handle_event()`. Attempting to instantiate a class that leaves either method unimplemented raises a `TypeError` at runtime.

#### Polymorphism

Polymorphism means that the same method call behaves differently depending on the actual object type.

`GameController` stores the currently active view as `_active_view: BaseView` and calls `draw()` on it unconditionally. The correct screen is drawn without the controller needing to know its concrete type:

```python
# src/controller.py
self._active_view: BaseView = self._menu_view   # starts as MenuView

# In run():
# Piešiame aktyvų vaizdą — polimorfizmas: tas pats draw() kviečiamas
# skirtinguose vaizduose (MenuView, GameView, ResultView)
self._active_view.draw()
```

When `_active_view` is reassigned to a `GameView` or `ResultView`, the same line `self._active_view.draw()` automatically calls the right implementation.

---

### 2.2 Design Pattern — Singleton

**Pattern used:** Singleton

**What it is:** The Singleton pattern ensures that a class has only one instance throughout the program's lifetime, and provides a global access point to it.

**Why it suits this program:** There can only ever be one Pygame window. Creating a second `Screen` object would cause a conflict. The Singleton guarantees this constraint at the language level.

**How it is implemented:**

```python
# src/views/screen.py
class Screen:
    _instance: "Screen | None" = None   # jedinstveni egzempliorius

    def __new__(cls) -> "Screen":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        if self._initialized:   # inicializuojame tik vieną kartą
            return
        pygame.init()
        self.surface = pygame.display.set_mode((WIDTH, HEIGHT))
        ...
        self._initialized = True
```

`__new__` is called before `__init__`. If `_instance` already exists, it is returned immediately and `__init__` is skipped via the `_initialized` guard. This means `Screen() is Screen()` is always `True`.

**Comparison with alternatives:**

- **Factory Method** could create view objects (menus, game screens), but does not prevent duplicate window creation.
- **Singleton** is the most suitable pattern here because the constraint is about *instance count*, not object creation logic.

---

### 2.3 Composition and Aggregation

**Composition** (strong ownership — child cannot exist without parent):

`Game` owns a `Player` — the player object is created outside and passed in, but the game logic is inseparable from the player's state. `Game.submit_letter()` directly mutates `player.guessed_letters`:

```python
# src/models/game.py
class Game:
    def __init__(self, word: str, player: Player) -> None:
        self.word = word.lower()
        self.player = player          # Game uses Player — composition

    def submit_letter(self, letter: str) -> bool:
        if self.status != "playing":
            return False
        is_new = self.player.guess_letter(letter)   # delegates to Player
        ...
```

**Aggregation** (weak ownership — parts can exist independently):

`GameController` holds references to `WordManager`, `Player`, and the view objects. Each of these could exist and be used independently of the controller:

```python
# src/controller.py
class GameController:
    def __init__(self) -> None:
        self.screen = Screen()
        self.word_manager = WordManager(Path("data/words.json"))
        self.player = Player()
        ...
```

`WordManager` reads the word list independently of any game session. `Player` accumulates score across multiple rounds and persists between `_start_game` calls.

---

### 2.4 File Reading and Writing

The program uses JSON files for persistent data.

**Reading — `data/words.json`** (loaded once at startup):

```python
# src/models/word_manager.py
class WordManager:
    def __init__(self, data_path: str | Path) -> None:
        with open(self._path, encoding="utf-8") as f:
            self._data: dict[str, list[str]] = json.load(f)
```

**Reading and writing — `data/scores.json`** (updated after every completed game):

```python
# src/controller.py
@staticmethod
def _load_scores() -> list[dict]:
    if not SCORES_PATH.exists():
        return []
    with open(SCORES_PATH, encoding="utf-8") as f:
        return json.load(f)

def _save_scores(self, points: int) -> None:
    entry = {"vardas": self.player.name, "taškai": points,
             "data": datetime.date.today().isoformat()}
    self.scores.append(entry)
    self.scores.sort(key=lambda x: x["taškai"], reverse=True)
    self.scores = self.scores[:100]   # top-100 cap
    with open(SCORES_PATH, "w", encoding="utf-8") as f:
        json.dump(self.scores, f, ensure_ascii=False, indent=2)
```

The file is created automatically on the first completed game. `ensure_ascii=False` preserves Lithuanian characters (ą, č, ę, ė, š, etc.) correctly.

---

### 2.5 Testing

Unit tests cover the entire model layer (29 tests). Tests are written using the **`unittest`** framework and can be run with either `pytest` or `python -m unittest`:

```bash
uv run pytest tests/ -v
# or
uv run python -m unittest discover tests/ -v
```

Tests are organised into three `TestCase` classes:

| Class | File | Tests |
|---|---|---|
| `TestWordManager` | `tests/test_word_manager.py` | 3 |
| `TestPlayer` | `tests/test_player.py` | 9 |
| `TestGame` | `tests/test_game.py` | 17 |

Example from `TestGame` demonstrating TDD coverage of the scoring formula:

```python
# tests/test_game.py
class TestGame(unittest.TestCase):
    def setUp(self) -> None:
        self.player = Player()
        self.game = Game("katė", self.player)

    def test_score_zero_errors(self) -> None:
        self.game.submit_word("katė")
        self.assertEqual(self.game.get_score(), 100)   # (6-0)*10+40

    def test_score_three_errors(self) -> None:
        for ch in "zxq":
            self.game.submit_letter(ch)
        self.game.submit_word("katė")
        self.assertEqual(self.game.get_score(), 70)    # (6-3)*10+40

    def test_score_zero_on_loss(self) -> None:
        for ch in "zxqwvj":
            self.game.submit_letter(ch)
        self.assertEqual(self.game.get_score(), 0)
```

---

## 3. Results and Summary

- The game fully implements the planned functional requirements: topic selection, letter and word guessing, a 6-life system, an ASCII hangman that progresses with each mistake, and a "Play Again" flow.
- The MVC separation was successfully maintained — the model classes (`Game`, `Player`, `WordManager`) contain zero Pygame imports and can be tested without a display, as confirmed by 29 passing unit tests.
- The main challenge was handling Lithuanian Unicode characters (ą, č, ė, š, ž, etc.) consistently: all comparisons are done after normalising to lowercase, and all file I/O uses `encoding="utf-8"` with `ensure_ascii=False`.
- A post-implementation code review uncovered a model-layer bug (moves accepted after game over) that was fixed by adding a `status != "playing"` guard — demonstrating the value of systematic review separate from initial implementation.
- The scoring formula `(6 − errors) × 10 + 40` produces values in the range 40–100 for a win, and 0 for a loss, which was verified through dedicated unit tests for each boundary case.

---

## 4. Conclusions

**What has this work achieved?**

A fully playable, well-structured Hangman game in Lithuanian that demonstrates all four OOP pillars in a practical context: encapsulation in the `Player` and `Game` models; abstraction through the `BaseView` ABC; inheritance in the three concrete view classes; and polymorphism in the single `self._active_view.draw()` call that drives the entire rendering loop. The Singleton pattern on `Screen` guarantees a single Pygame window for the program's lifetime.

**What is the result?**

A Python application with 12 source files, 29 passing unit tests, JSON-based score persistence, and a clean MVC architecture that separates game logic from rendering entirely.

**Future prospects:**

- **New topics** — add a new array to `data/words.json`; no code changes required.
- **AI player** — create `AIPlayer(Player)` that overrides `guess_letter()` with a frequency-based letter selection strategy; the `Game` class accepts any `Player` instance.
- **Difficulty levels** — subclass `Game` (e.g., `HardGame`) with fewer allowed errors or a timer.
- **Multiplayer** — the turn-based structure already supports alternating players; extend `GameController` to hold a list of `Player` objects.
