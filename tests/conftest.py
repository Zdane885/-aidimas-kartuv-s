# Nustatome dummy SDL draiverį prieš importuojant pygame,
# kad testai veiktų be realaus ekrano.
import os

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
