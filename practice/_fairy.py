"""
Fairy-Stockfish practice opponents for the finals (Atomic and other rule variants): shared helper.

PRACTICE ONLY. Fairy-Stockfish (and any other engine) is NOT allowed inside your
submission: the arena has no engine, and the code check rejects chess.engine.

Fairy-Stockfish is a free version of Stockfish that also plays chess variants such as Atomic.
The Windows and Linux programs are included in this folder (Fairy-Stockfish 14, GPLv3; see
FAIRY-STOCKFISH-LICENSE.txt, source at https://github.com/fairy-stockfish/Fairy-Stockfish).
On a Mac, download the macOS program from
https://github.com/fairy-stockfish/Fairy-Stockfish/releases and run play_local.py with
--fairy "path/to/that/file" (or put it in this folder, named fairy-stockfish).

Ratings are approximate: they are calibrated for normal chess at longer time controls,
not for Atomic at one second per move.
"""

import atexit
import os
import shutil
import sys
from pathlib import Path

import chess.engine

# Program names to look for in this folder and on the PATH, for this computer's system.
if sys.platform.startswith("win"):
    NAMES = ["fairy-stockfish_x86-64.exe", "fairy-stockfish.exe", "fairy-stockfish-largeboard_x86-64.exe"]
elif sys.platform.startswith("linux"):
    NAMES = ["fairy-stockfish_x86-64", "fairy-stockfish", "fairy-stockfish-largeboard_x86-64"]
else:   # macOS: the bundled Linux/Windows programs don't run there
    NAMES = ["fairy-stockfish", "fairy-stockfish-macos"]


def find_fairy():
    path = os.environ.get("FAIRY_STOCKFISH_PATH")
    if not path:
        here = Path(__file__).resolve().parent
        path = next((str(here / n) for n in NAMES if (here / n).is_file()), None) \
            or next((shutil.which(n) for n in NAMES if shutil.which(n)), None)
    if not path or not os.path.isfile(path):
        where = ("Download the macOS program from https://github.com/fairy-stockfish/Fairy-Stockfish/releases"
                 if sys.platform == "darwin" else
                 "It should be in the practice/ folder; download it again from "
                 "https://github.com/fairy-stockfish/Fairy-Stockfish/releases if it's missing")
        raise RuntimeError(f"Fairy-Stockfish not found. {where}, and give its location with --fairy PATH.")
    if os.name == "posix" and not os.access(path, os.X_OK):
        try:                                  # e.g. after downloading the kit as a ZIP
            os.chmod(path, os.stat(path).st_mode | 0o111)
        except OSError:
            pass
    return path


class FairyBot:
    def __init__(self, elo=None, skill=None):
        self.engine = chess.engine.SimpleEngine.popen_uci(find_fairy())
        atexit.register(self.close)
        opts = self.engine.options
        config = {k: v for k, v in (("Threads", 1), ("Hash", 16)) if k in opts}
        if elo is not None:
            lo, hi = opts["UCI_Elo"].min, opts["UCI_Elo"].max
            used = max(lo, min(hi, elo))
            if used != elo:
                print(f"[practice] this Fairy-Stockfish supports Elo {lo}-{hi}; using {used} instead of {elo}",
                      file=sys.stderr)
            config.update({"UCI_LimitStrength": True, "UCI_Elo": used})
        elif skill is not None:
            config["Skill Level"] = skill
        self.engine.configure(config)

    def move(self, board, time_limit):
        # python-chess tells the engine the variant (e.g. atomic) and Chess960 automatically.
        return self.engine.play(board, chess.engine.Limit(time=max(0.02, time_limit * 0.5))).move

    def close(self):
        try:
            self.engine.quit()
        except Exception:
            pass
