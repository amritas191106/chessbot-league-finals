"""Practice opponent: Fairy-Stockfish, about 2100 Elo. Plays Atomic and other variants.
Needs Fairy-Stockfish downloaded (see _fairy.py). PRACTICE ONLY: engines are not allowed in submissions."""

from _fairy import FairyBot

_bot = FairyBot(elo=2100)


def get_move(board, time_limit):
    return _bot.move(board, time_limit)
