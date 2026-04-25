# src/views/screen.py
"""
Pygame ekrano inicializacija, spalvų konstantos ir Button pagalbinė klasė.
Visi kiti vaizdai naudoja šias konstantas ir Screen objektą.
"""
import pygame

# Ekrano matmenys
WIDTH, HEIGHT = 800, 600

# Spalvų paletė
BG = (30, 30, 30)           # fonas
TEXT = (220, 220, 220)       # pagrindinis tekstas
ACCENT = (100, 200, 100)     # akcentas (žalia)
ERROR_COLOR = (200, 100, 100)  # klaidos spalva (raudona)
SUBTEXT = (150, 150, 150)    # antraeilis tekstas
BTN = (60, 60, 80)           # mygtuko fonas
BTN_HOVER = (80, 80, 110)    # mygtuko fonas (hover)
BTN_DANGER = (80, 40, 40)    # pavojingo mygtuko fonas
BTN_DANGER_HOVER = (110, 60, 60)


class Button:
    """Pygame mygtukas su hover efektu."""

    def __init__(
        self,
        rect: tuple[int, int, int, int],
        text: str,
        font: pygame.font.Font,
        color: tuple = BTN,
        hover_color: tuple = BTN_HOVER,
        text_color: tuple = TEXT,
    ) -> None:
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.text_color = text_color

    def draw(self, surface: pygame.Surface) -> None:
        """Piešia mygtuką su hover efektu."""
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=8)
        text_surf = self.font.render(self.text, True, self.text_color)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)

    def is_clicked(self, event: pygame.event.Event) -> bool:
        """Grąžina True jei mygtukas buvo paspaustas kairysis pelės klavišu."""
        return (
            event.type == pygame.MOUSEBUTTONDOWN
            and event.button == 1
            and self.rect.collidepoint(event.pos)
        )


class Screen:
    """
    Apgaubia Pygame langą ir šriftus.
    Realizuoja Singleton šabloną — užtikrina, kad egzistuotų tik vienas
    Pygame langas per visą programos gyvavimo laikotarpį.
    """

    _instance: "Screen | None" = None  # Singleton egzempliorius

    def __new__(cls) -> "Screen":
        """Singleton: grąžina esamą egzempliorių arba sukuria naują."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        # Inicializuojame tik vieną kartą, net jei Screen() kviečiamas kelis kartus
        if self._initialized:
            return
        pygame.init()
        self.surface = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pakabintas")
        self.clock = pygame.time.Clock()

        # Šriftai — monospace gerai atspindi ASCII hangmaną
        self.font_small = pygame.font.SysFont("monospace", 18)
        self.font_mid = pygame.font.SysFont("monospace", 24)
        self.font_large = pygame.font.SysFont("monospace", 36)
        self.font_title = pygame.font.SysFont("monospace", 52, bold=True)
        self._initialized = True

    def fill(self) -> None:
        """Užpildo foną fono spalva."""
        self.surface.fill(BG)

    def flip(self) -> None:
        """Atnaujina ekraną."""
        pygame.display.flip()

    def tick(self, fps: int = 60) -> None:
        """Riboja FPS."""
        self.clock.tick(fps)

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple,
        x: int,
        y: int,
        center: bool = False,
    ) -> None:
        """
        Piešia tekstą ekrane.
        Jei center=True, koordinatės (x, y) yra teksto centras.
        """
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=(x, y)) if center else surf.get_rect(topleft=(x, y))
        self.surface.blit(surf, rect)
