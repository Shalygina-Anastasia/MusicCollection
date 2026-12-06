"""
Модуль __init__.py: инициализация пакета music_collection.
Импортирует все классы и константы для удобного доступа
"""
from .constants import *

from .track import Track
from .artist import Artist
from .playlist import Playlist

__all__ = [
    "Track",
    "Artist",
    "Playlist",
]
