#!/usr/bin/env python3
"""
Play games on your own laptop with the same referee as the official arena.
In this finals kit, games are Chess960 with ATOMIC rules at 1 s per move by default,
exactly like the finals.

Examples
--------
  python play_local.py                              # my_bot vs house level 1, 4 games
  python play_local.py --vs level2 --games 10       # vs house level 2
  python play_local.py --vs path/to/old_bot.py      # your new version vs your old one
  python play_local.py --vs fairy1500               # vs Fairy-Stockfish (included for Windows/Linux)
  python play_local.py --vs level2 --show           # print every move
  python play_local.py --vs human                   # play Atomic against your bot yourself
  python play_local.py --vs level1 --pgn games.pgn  # save the games

Opponents: random, greedy, level1, level2, human, fairy-skill0, fairy1500, fairy2100,
fairy-max, or a path to any bot (.py file or folder).
"""

import argparse
import os
import sys
from pathlib import Path

if sys.version_info < (3, 10):
    sys.exit("Please use Python 3.10 or newer (the arena runs Python 3.14).")

from core import config, variants
from core.bot_runner import BotProcess, HumanPlayer
from core.positions import pick_positions
from core.referee import play_game

KIT = Path(__file__).resolve().parent
FINALS_VARIANT = "atomic"                       # the finals rule variant
FINALS_TIME = config.TIME_PER_MOVE["round3"]    # 1 s per move
NAMED = {
    "random": KIT / "examples" / "random_bot.py",
    "greedy": KIT / "examples" / "greedy_bot.py",
    "level1": KIT / "house_bots" / "level1.py",
    "level2": KIT / "house_bots" / "level2.py",
    # Practice only (needs Fairy-Stockfish downloaded; engines are NOT allowed in submissions):
    "fairy-skill0": KIT / "practice" / "fairy_skill0.py",
    "fairy1500": KIT / "practice" / "fairy_1500.py",
    "fairy2100": KIT / "practice" / "fairy_2100.py",
    "fairy-max": KIT / "practice" / "fairy_max.py",
}


def make_player(spec, name=None):
    if spec == "human":
        return HumanPlayer()
    path = NAMED.get(spec, spec)
    return BotProcess(path, name=name or (spec if spec in NAMED else None))


def main():
    ap = argparse.ArgumentParser(description="Play local finals games (Chess960, Atomic rules, 1 s per move) with the official referee.")
    ap.add_argument("--me", default=str(KIT / "my_bot"), help="your bot: folder with bot.py, or a .py file (default: my_bot)")
    ap.add_argument("--vs", default="level1", help="opponent: random, greedy, level1, level2, human, fairy-skill0, fairy1500, fairy2100, "
                         "fairy-max, or a path")
    ap.add_argument("--games", type=int, default=4, help="number of games; colours alternate (default 4)")
    ap.add_argument("--time", type=float, default=FINALS_TIME, help=f"seconds per move (default {FINALS_TIME} = the finals)")
    ap.add_argument("--seed", type=int, default=None, help="seed for the Chess960 positions (default: random)")
    ap.add_argument("--position", type=int, default=None, help="use one Chess960 position for every game (0-959; 518 = normal chess)")
    ap.add_argument("--show", action="store_true", help="print every move")
    ap.add_argument("--pgn", help="save all games to this PGN file")
    ap.add_argument("--variant", default=FINALS_VARIANT, help=f"rule variant (default {FINALS_VARIANT} = the finals; see --list-variants)")
    ap.add_argument("--list-variants", action="store_true", help="list the rule variants and exit")
    ap.add_argument("--fairy", help="path to the Fairy-Stockfish program (for the fairy-* practice opponents)")
    args = ap.parse_args()

    if args.list_variants:
        print("Rule variants (core/variants.py):", ", ".join(variants.available()))
        return
    try:
        variants.find(args.variant)
    except ValueError as e:
        sys.exit(str(e))

    if args.vs.startswith("stockfish") or args.me.startswith("stockfish"):
        sys.exit("Normal Stockfish can't play Atomic. Practise against Fairy-Stockfish instead: "
                 "--vs fairy-skill0 / fairy1500 / fairy2100 / fairy-max (see the README).")
    if args.fairy:
        os.environ["FAIRY_STOCKFISH_PATH"] = str(Path(args.fairy).expanduser().resolve())
    if args.vs.startswith("fairy") or args.me.startswith("fairy"):
        sys.path.insert(0, str(KIT / "practice"))
        from _fairy import find_fairy
        try:
            print(f"Using Fairy-Stockfish: {find_fairy()}  (practice only, ratings are approximate)")
        except RuntimeError as e:
            sys.exit(str(e))

    if args.vs == "human":
        args.games = min(args.games, 2)
        args.show = False

    # Each position is played twice, once with each colour, like in the competition.
    n_positions = (args.games + 1) // 2
    if args.position is not None:
        positions = [args.position] * n_positions
    else:
        import random
        positions = pick_positions(n_positions, args.seed if args.seed is not None else random.randrange(10**9))

    me_name = "my_bot" if Path(args.me).resolve() == (KIT / "my_bot").resolve() else None
    score = {"me": 0.0, "opp": 0.0}
    pgns = []
    rules = "" if args.variant == "standard" else f" with {args.variant} rules"
    print(f"Playing {args.games} game(s) of Chess960{rules} at {args.time}s per move.\n")

    for g in range(args.games):
        pid = positions[g // 2]
        me = make_player(args.me, me_name)
        opp = make_player(args.vs)
        me_white = (g % 2 == 0)
        white, black = (me, opp) if me_white else (opp, me)

        def show(board, move, secs):
            if args.show:
                side = "White" if board.turn else "Black"
                print(f"  {board.fullmove_number:>3}{'.' if board.turn else '...'} {board.san(move):<8} "
                      f"({side}, {secs:.3f}s)")

        print(f"Game {g + 1}: {white.name} (White) vs {black.name} (Black), position #{pid}")
        r = play_game(white, black, pid, args.time, variant=args.variant, on_move=show)
        my_points = r.score_for(me_white)
        score["me"] += my_points
        score["opp"] += 1 - my_points
        verdict = {1.0: "WIN", 0.0: "LOSS", 0.5: "DRAW"}[my_points]
        print(f"   -> {r.result}  {r.reason}, {r.plies} plies  [{me.name}: {verdict}]")
        my_times = r.think_times.get(me.name, [])
        if my_times:
            print(f"      {me.name} thinking time: avg {sum(my_times) / len(my_times):.3f}s, "
                  f"max {max(my_times):.3f}s (limit {args.time}s)")
        if r.error:
            print("      DETAILS:", r.error.strip().replace("\n", "\n      "))
        print()
        pgns.append(r.pgn)

    print(f"Final score: {me.name} {score['me']:g} - {score['opp']:g} {opp.name}")
    if args.pgn:
        Path(args.pgn).write_text("\n\n".join(pgns) + "\n", encoding="utf-8")
        print(f"Games saved to {args.pgn} (open them in lichess.org/paste to replay).")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nStopped.")
