# Chessbot League 2026: Finals Starter Kit

The starter kit for the **8 finalists**. It uses the same referee and the same submission check as the arena, set up for the finals: every command here plays and checks **Atomic** rules (still Chess960) at **1 s per move** by default. It also adds **Fairy-Stockfish practice opponents**, so you can test against a strong engine that plays Atomic (see [Practising against Fairy-Stockfish](#practising-against-fairy-stockfish-optional)).

**Finals rules:** Atomic (still Chess960), 1 s per move ·
**Finals submissions close:** 16 December 2026, 11:59 PM IST

```bash
python play_local.py --vs level2                                     # quick check under the finals rules
python play_local.py --vs fairy1500                                  # strong practice (Mac: see below)
python make_submission.py                                            # build and check your finals zip
```
---

## 1. Setup (2 minutes)

You need **Python 3.10 or newer** (any version from 3.10 up works; the arena runs 3.14).

```bash
git clone https://github.com/amritas191106/chessbot-league-finals.git
cd chessbot-league-finals

python -m venv venv
# Windows:      venv\Scripts\activate
# Mac / Linux:  source venv/bin/activate

pip install -r requirements.txt
python play_local.py
```

If you see Atomic games being played, you're ready. Then copy your current `bot.py` (and your `README.md`) into `my_bot/` and start adapting it.

## 2. What's in the kit

```
my_bot/
  bot.py            <- YOUR BOT. Your whole bot goes in this ONE file (max 100 KB)
  README.md         <- describe your approach and what you changed for Atomic (required)
examples/
  random_bot.py     plays random legal moves
  greedy_bot.py     looks one move ahead
house_bots/
  level1.py         simple practice opponent (plays Atomic, doesn't think about explosions)
  level2.py         a slightly stronger simple practice opponent
practice/           Fairy-Stockfish practice opponents for Atomic (Windows + Linux engines included)
play_local.py       play games: your bot vs anything, or vs you (Atomic, 1 s per move by default)
validate.py         checks your finals submission exactly like the arena will
make_submission.py  builds submission.zip correctly + validates it
core/               the referee (same code as the arena; no need to edit)
  variants.py       rule variants, including Atomic
```

## 3. Your bot in the finals

Everything happens in **`my_bot/bot.py`**:

```python
import chess

def get_move(board: chess.Board, time_limit: float) -> chess.Move:
    # board: the current position (your turn), with the full move history.
    #        In the finals it is a chess.variant.AtomicBoard.
    # time_limit: seconds you have for THIS move (1 s in the finals)
    return best_move   # must be one of board.legal_moves
```

- You get a fresh `board` every move, so it's safe to `push()`/`pop()` on it.
- Global variables persist **between moves of one game**, not between games.
- **Your submission is one file: `bot.py` (at most 100 KB).** Only `bot.py` runs in the arena, so don't split your bot into helper modules or load data files: put everything (search, evaluation, tables) in `bot.py`. `validate.py` fails a bot that imports its own helper file.
- **Let the board handle the Atomic rules:** `board.legal_moves`, `board.push(m)`, `board.pop()`, `board.is_game_over()`, `board.outcome()`. Never build a new `chess.Board` from the position: it would forget the Atomic rules, and your bot could play an illegal move, which loses the game.

## 4. Testing

`play_local.py` plays under the finals conditions (Atomic, 1 s per move) unless you say otherwise:

```bash
python play_local.py                            # vs house level 1, 4 games
python play_local.py --vs level2 --games 10     # vs house level 2
python play_local.py --vs path/to/old_bot.py    # your new version vs your old one
python play_local.py --vs level2 --show         # print every move
python play_local.py --vs human                 # play Atomic against your bot yourself
python play_local.py --vs level2 --pgn g.pgn    # save games
```

Opponents: `random`, `greedy`, `level1`, `level2`, `human`, the Fairy-Stockfish opponents below, or a path to any bot file. The house bots are easy opponents in Atomic (they don't think about explosions), so the best strength tests are your own previous version and Fairy-Stockfish.

### Practising against Fairy-Stockfish (optional)

**Fairy-Stockfish** is a free version of the Stockfish engine that plays chess variants, including Atomic (normal Stockfish can't). The kit can use it as a sparring partner at four strengths:

| Opponent | Strength |
|---|---|
| `fairy-skill0` | its weakest setting |
| `fairy1500` | about 1500 Elo |
| `fairy2100` | about 2100 Elo |
| `fairy-max` | full strength (very strong) |

**Windows and Linux:** the engine is already included in the `practice/` folder, so just run:

```bash
python play_local.py --vs fairy1500
```

**Mac:** download the macOS program from the [Fairy-Stockfish releases page](https://github.com/fairy-stockfish/Fairy-Stockfish/releases), make it runnable with `chmod +x <file>`, then point the kit at it (or put it in `practice/` named `fairy-stockfish` and leave out `--fairy`):

```bash
python play_local.py --vs fairy1500 --fairy "path/to/fairy-stockfish"
```

- **Practice only.** Fairy-Stockfish (or any other engine) inside your submission is banned. The arena doesn't have it, and `validate.py` rejects `chess.engine`.
- The ratings are approximate: they're calibrated for normal chess at longer time controls, not Atomic at 1 s per move.
- Fairy-Stockfish 14 is free software (GPLv3): see `practice/FAIRY-STOCKFISH-LICENSE.txt`, source at [github.com/fairy-stockfish/Fairy-Stockfish](https://github.com/fairy-stockfish/Fairy-Stockfish).

## 5. Submitting

**Finals deadline: 16 December 2026, 11:59 PM IST.**

```bash
python make_submission.py
```

This puts `my_bot/bot.py` and `my_bot/README.md` into `submission.zip` (nothing else) and checks it under the finals conditions (Atomic, 1 s per move). If it says **PASSED**, **rename `submission.zip` to your team name** (e.g. `QueenQuants.zip`) and upload it on the **finals form shared in the finalists group**. One finals submission per team; if you don't resubmit, your current bot plays.

To validate a zip you built yourself: `python validate.py your.zip`

## 6. Finals rules in short

| | |
|---|---|
| Game | **Chess960** (Fischer Random) with **Atomic** rules: every capture explodes the pieces around it, and blowing up the enemy king wins |
| Time | Finals: **1 s/move** (+50 ms tolerance) |
| Compute | 1 CPU core, 256 MB RAM, no network |
| Libraries | Python standard library, `chess`, `numpy` |
| Submission | **one file, `bot.py`, ≤ 100 KB**, zipped with your `README.md` (`make_submission.py` does this). Nothing else is used. |
| Instant loss | illegal move, timeout, crash, returning anything but a legal `chess.Move` |
| Draws | stalemate, threefold repetition, 50-move rule, insufficient material, 200 plies |
| Banned | neural networks of any kind (pretrained, downloaded or self-trained), other engines (Stockfish, Sunfish, ...) incl. `chess.engine`, opening books, tablebases, threads/processes, network, `exec`/`eval`/`compile`, and loading packed code or data (`pickle`, `base64`, `zlib`, `marshal`, ...) |

**Format:** round robin among the 8 finalists, 8 games per pair. Every pair plays the same 4 start positions twice, once with each colour, so neither side gets a colour advantage.

Every finals submission is checked for code similarity against the other finalists and against public engines.

## 7. How to get better at Atomic (a roadmap)

1. **Make it play legal Atomic first.** Work on the `board` you are given (or `board.copy()`), never on a new `chess.Board`, which would forget the Atomic rules. End the search with `board.is_game_over()` / `board.outcome()`, and score a blown-up king like checkmate.
2. **Re-think captures.** A capture removes your capturing piece *and* every non-pawn piece next to the target, yours included. Judge a capture by the total value of everything that explodes on both sides, not by "most valuable victim, least valuable attacker".
3. **Watch the squares around both kings.** Any capture on a square next to a king blows that king up and ends the game. Look for these captures for yourself, and stop the opponent from getting them. Note that pieces right next to your own king can be a liability.
4. **Kings touching kings.** Two kings may stand side by side, and then neither can be blown up (the explosion would destroy both). It's a known defensive trick, so make sure your search allows for it.
5. **Pawns matter more.** A nearby explosion never removes a pawn (only capturing, or being captured, does), so pawns make good shields and long-lasting pieces.
6. **Move ordering and quiescence for Atomic.** Search king-exploding captures first, then other captures by their explosion value. Keep searching captures at the leaves, but count explosions correctly.
7. **Re-tune your evaluation.** Piece values, piece-square tables and king safety from normal chess don't carry over directly. Tune them with self-play and against Fairy-Stockfish.
8. **Test at the finals conditions.** Atomic move generation is a little slower, so check your timing with `play_local.py` (it plays at the finals' 1 s per move), and play your new version against your old one: it should clearly win.

Resources: [Atomic rules on lichess](https://lichess.org/variant/atomic) · [python-chess variants](https://python-chess.readthedocs.io/en/latest/variant.html) · [Chess Programming Wiki](https://www.chessprogramming.org) (for search: *Alpha-Beta*, *Quiescence Search*, *Move Ordering*)

## 8. FAQ

**My bot is fast on my laptop. Will it time out in the arena?** The arena laptop may be slower than yours. Stop thinking at about 70 to 80% of `time_limit` and always keep a "best move so far".

**Can I print debug output?** Yes. Prints are shown in your terminal and never interfere with the game.

**Can I use AI tools?** Yes, AI tools (ChatGPT, Claude, Copilot, ...) are allowed. But both team members must understand your bot: winning teams take a short viva on their bot's algorithm before results are final, and a team that can't explain it may be disqualified. Describe your approach in `my_bot/README.md`.

**Something's broken in the kit?** Ask in the finalists group.
