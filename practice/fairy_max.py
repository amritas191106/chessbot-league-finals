"""Practice opponent: Fairy-Stockfish, full strength. Plays Atomic and other variants.
Needs Fairy-Stockfish downloaded (see _fairy.py). PRACTICE ONLY: engines are not allowed in submissions."""

from _fairy import FairyBot

_bot = FairyBot(skill=20)


def get_move(board, time_limit):
    return _bot.move(board, time_limit)
