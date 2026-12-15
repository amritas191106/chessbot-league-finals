"""
Chessbot League: your bot.

The arena imports this file and calls get_move() every time it is your turn.
Right now it plays a random legal move. Make it smarter!

Rules of the interface:
  * get_move(board, time_limit) must return a chess.Move from board.legal_moves.
  * You have `time_limit` seconds: 1 s per move in the finals. Going over loses the game.
  * Submit ONE file, bot.py (at most 100 KB), using python-chess, numpy and the
    standard library. Only bot.py is used: no helper modules or data files.
    Memory: 256 MB, so keep big caches (transposition tables) bounded.
  * Global variables survive between moves of the same game, not between games.
  * The finals use ATOMIC rules: `board` is a chess.variant.AtomicBoard. Use it for
    the rules (board.legal_moves, board.push(), board.pop(), board.is_game_over() ...)
    and never build a new chess.Board, which would forget the Atomic rules.

Docs: https://python-chess.readthedocs.io
"""

import random
import time

import chess


def get_move(board: chess.Board, time_limit: float) -> chess.Move:
    start = time.perf_counter()
    deadline = start + time_limit * 0.8       # keep a safety margin

    moves = list(board.legal_moves)

    # TODO: replace this with your own evaluation + search.
    # Tip: always keep a "best move so far", and return it if time runs out:
    #
    #     best = moves[0]
    #     for move in moves:
    #         if time.perf_counter() > deadline:
    #             break
    #         ... score the move, update best ...
    #     return best

    return random.choice(moves)
