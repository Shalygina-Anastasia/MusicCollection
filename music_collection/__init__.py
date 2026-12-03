#!/usr/bin/env python3

"""
Модуль __init__.py: инициализация пакета music_collection.
Импортирует все классы и константы для удобного доступа
"""
from .constants import (
    MIN_DURATION,
    MAX_DURATION,
    MIN_PLAYLIST_LENGTH,
    MAX_PLAYLIST_LENGTH,
    SECOND_IN_MINUTE,
    MAX_NAME_LENGTH
    )

from .track import Track
from .artist import Artist
from .playlist import Playlist

__all__ = [
    "MIN_DURATION",
    "MAX_DURATION",
    "MIN_PLAYLIST_LENGTH",
    "MAX_PLAYLIST_LENGTH",
    "SECOND_IN_MINUTE",
    "MAX_NAME_LENGTH",
    "Track",
    "Artist",
    "Playlist",
]
