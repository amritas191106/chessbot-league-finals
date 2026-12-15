"""Practice opponent: Fairy-Stockfish, about 1500 Elo. Plays Atomic and other variants.
Needs Fairy-Stockfish downloaded (see _fairy.py). PRACTICE ONLY: engines are not allowed in submissions."""

from _fairy import FairyBot

_bot = FairyBot(elo=1500)


def get_move(board, time_limit):
    return _bot.move(board, time_limit)
