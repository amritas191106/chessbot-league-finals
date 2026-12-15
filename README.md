# Chessbot League 2026: Finals Starter Kit

**Quant Club, IIT Bombay.** The starter kit for the **8 finalists**, with everything you need to adapt your bot to the finals rules.

This is the same kit as the [main starter kit](https://github.com/amritas191106/chessbot-league-starter-kit), with one addition: **Fairy-Stockfish practice opponents**, so you can test your bot against a strong engine under **Atomic** rules (see [Finals: practising Atomic against Fairy-Stockfish](#finals-practising-atomic-against-fairy-stockfish-optional)).

**Finals rules:** Atomic (still Chess960), 1 s per move · **Finals submissions close:** 16 December 2026, 11:59 PM IST, on the finals form shared in the finalists group

```bash
python play_local.py --variant atomic --time 1.0 --vs level2                        # quick check
python play_local.py --variant atomic --time 1.0 --vs fairy1500 --fairy "path/to/fairy-stockfish"   # strong practice
python make_submission.py --round 3 --variant atomic                                # build and check your finals zip
```

**Problem statement:** [problem_statement.pdf](problem_statement.pdf) · **Doubts:** [WhatsApp community](https://chat.whatsapp.com/LjkQDEOALL2CFDgPQYahcP)

---

## 1. Setup (2 minutes)

You need **Python 3.10 or newer** (any version from 3.10 up works; the arena runs 3.14).

```bash
git clone <this repo's URL>
cd chessbot-league-starter-kit

python -m venv venv
# Windows:      venv\Scripts\activate
# Mac / Linux:  source venv/bin/activate

pip install -r requirements.txt
python play_local.py
```

If you see games being played, you're ready.

## 2. What's in the kit

```
my_bot/
  bot.py            <- YOUR BOT. Your whole bot goes in this ONE file (max 100 KB)
  README.md         <- describe your approach (required)
examples/
  random_bot.py     plays random legal moves
  greedy_bot.py     looks one move ahead (read this first)
house_bots/
  level1.py         house bot level 1 (Pawn)
  level2.py         house bot level 2 (Knight). Levels 3 to 7 are secret.
practice/           optional Stockfish practice opponents (needs Stockfish installed)
play_local.py       play games: your bot vs anything, or vs you
validate.py         checks your submission exactly like the arena will
make_submission.py  builds submission.zip correctly + validates it
core/               the referee (same code as the arena; no need to edit)
  variants.py       rule variants (the finals' rule change will be added here)
```

## 3. Writing your bot

Everything happens in **`my_bot/bot.py`**:

```python
import chess

def get_move(board: chess.Board, time_limit: float) -> chess.Move:
    # board: the current position (your turn), with the full move history
    # time_limit: seconds you have for THIS move
    return best_move   # must be one of board.legal_moves
```

- You get a fresh `board` every move, so it's safe to `push()`/`pop()` on it.
- Global variables persist **between moves of one game**, not between games.
- **Your submission is one file: `bot.py` (at most 100 KB).** Only `bot.py` runs in the arena, so don't split your bot into helper modules or load data files: put everything (search, evaluation, piece-square tables) in `bot.py`. `validate.py` fails a bot that imports its own helper file.
- Use python-chess for the rules: `board.legal_moves`, `board.push(m)`, `board.pop()`, `board.is_checkmate()`, `board.is_game_over()`. **Never hard-code chess rules.** Later rounds may change them.

## 4. Testing

```bash
python play_local.py                          # vs house level 1, 4 games
python play_local.py --vs level2 --games 10   # vs house level 2
python play_local.py --vs greedy --show       # print every move
python play_local.py --vs human               # play against your bot yourself
python play_local.py --vs level2 --pgn g.pgn  # save games (replay at lichess.org/paste)
python play_local.py --time 0.5               # Round 2 time limit
python play_local.py --variant threecheck     # play under different rules
python play_local.py --list-variants          # which rule variants exist
```

Opponents: `random`, `greedy`, `level1`, `level2`, `human`, or a path to any bot file.

Playing a few games under other rules (`--variant`) is a quick way to check your bot doesn't hard-code chess rules.

### Practising against Stockfish (optional)

Stockfish is the world's strongest chess engine. The kit can use it as a sparring partner at five strengths:

| Opponent | Strength |
|---|---|
| `stockfish-skill0` | Stockfish's weakest setting |
| `stockfish1320` | about 1320 Elo |
| `stockfish1500` | about 1500 Elo |
| `stockfish2100` | about 2100 Elo |
| `stockfish2800` | about 2800 Elo |

```bash
python play_local.py --vs stockfish1500 --games 6
```

Install Stockfish first: Linux `sudo apt install stockfish`, Mac `brew install stockfish`, Windows: download it from [stockfishchess.org](https://stockfishchess.org/download/) and add `--stockfish "C:\path\to\stockfish.exe"`.

- **Practice only.** Stockfish (or any engine) inside your submission is banned. The arena doesn't have it, and `validate.py` rejects `chess.engine`.
- The ratings are approximate: Stockfish calibrates them against other engines at longer time controls, in normal chess.
- Stockfish only plays normal Chess960 rules. For rule variants, practise against `level1` / `level2`, or Fairy-Stockfish (below).
- For a sense of scale: in our tests, our secret house level 3 beats `stockfish-skill0` and plays roughly even with `stockfish1500`.

### Finals: practising Atomic against Fairy-Stockfish (optional)

Normal Stockfish can't play Atomic, but **Fairy-Stockfish** can. It's a free version of Stockfish that plays chess variants. The kit can use it as a sparring partner at four strengths:

| Opponent | Strength |
|---|---|
| `fairy-skill0` | its weakest setting |
| `fairy1500` | about 1500 Elo |
| `fairy2100` | about 2100 Elo |
| `fairy-max` | full strength (very strong) |

1. Download it from the [Fairy-Stockfish releases page](https://github.com/fairy-stockfish/Fairy-Stockfish/releases): Windows `fairy-stockfish_x86-64.exe`, Linux `fairy-stockfish_x86-64`, Mac the macOS file. (Linux/Mac: make it runnable with `chmod +x <file>`.)
2. Point the kit at it:

```bash
python play_local.py --variant atomic --time 1.0 --vs fairy1500 --fairy "path/to/fairy-stockfish_x86-64"
```

(Or put the file in the `practice/` folder and leave out `--fairy`.)

- **Practice only.** Fairy-Stockfish (or any engine) inside your submission is banned, exactly like Stockfish.
- The ratings are approximate: they're calibrated for normal chess at longer time controls, not Atomic at 1 s per move.

## 5. Submitting

**Finals deadline: 16 December 2026, 11:59 PM IST.**

```bash
python make_submission.py --round 3 --variant atomic
```

This puts `my_bot/bot.py` and `my_bot/README.md` into `submission.zip` (nothing else) and checks it under Atomic rules. If it says **PASSED**, **rename `submission.zip` to your team name** (e.g. `QueenQuants.zip`) and upload it on the **finals form shared in the finalists group**. One finals submission per team; if you don't resubmit, your current bot plays.

To validate a zip you built yourself: `python validate.py your.zip --round 3 --variant atomic`

### Finals (top 8 only)
The finals are played under **Atomic** rules, which python-chess already knows: you don't need any new files. Your bot receives a `chess.variant.AtomicBoard`, and `board.legal_moves`, `push()`/`pop()` and `is_game_over()` follow the Atomic rules. Test at the finals time limit before you submit; an illegal move or a timeout loses the game:

```bash
python play_local.py --variant atomic --time 1.0 --vs level2
python make_submission.py --round 3 --variant atomic   # builds submission.zip and validates it at 1 s/move under Atomic
```

## 6. Rules in short

| | |
|---|---|
| Game | **Chess960** (Fischer Random): back-rank pieces are shuffled each game |
| Time | Round 1: **0.25 s/move** · Round 2: 0.5 s · Round 3: 1 s (+50 ms tolerance) |
| Compute | 1 CPU core, 256 MB RAM, no network |
| Libraries | Python standard library, `chess`, `numpy` |
| Submission | **one file, `bot.py`, ≤ 100 KB**, zipped with your `README.md` (`make_submission.py` does this). Nothing else is used. |
| Instant loss | illegal move, timeout, crash, returning anything but a legal `chess.Move` |
| Draws | stalemate, threefold repetition, 50-move rule, insufficient material, 200 plies |
| Banned | neural networks of any kind (pretrained, downloaded or self-trained), other engines (Stockfish, Sunfish, ...) incl. `chess.engine`, opening books, tablebases, threads/processes, network, `exec`/`eval`/`compile`, and loading packed code or data (`pickle`, `base64`, `zlib`, `marshal`, ...) |

**Rounds:** (1) 24 games against house bot levels 2 to 7, 4 per level, of increasing strength (wins worth 1 to 6 points, max 84), top 16 advance → (2) round robin among the 16, 4 games per pair, top 8 advance → (3) **a surprise rule change** is revealed to the top 8; adapt your bot in 24 hours; final round robin, 8 games per pair.

Every submission is checked for code similarity against all other teams and against public engines.

## 7. How to get better (a roadmap)

1. **Read `examples/greedy_bot.py`.** Understand push → evaluate → pop.
2. **Minimax / negamax:** look 2 or 3 moves ahead, assuming the opponent plays well.
3. **Alpha-beta pruning:** the same result as minimax, much faster.
4. **Better evaluation:** piece-square tables, king safety, pawn structure, mobility.
5. **Move ordering:** try captures first (MVV-LVA) so alpha-beta prunes more.
6. **Quiescence search:** keep searching captures at the leaves, so the bot stops blundering pieces.
7. **Iterative deepening:** search depth 1, 2, 3, ... until time runs out, always keeping the best move so far.
8. **Transposition table:** remember positions you've already searched.

Resources: [python-chess docs](https://python-chess.readthedocs.io) · [Chess Programming Wiki](https://www.chessprogramming.org) (start with *Minimax*, *Alpha-Beta*, *Evaluation*, *Quiescence Search*)

## 8. FAQ

**My bot is fast on my laptop. Will it time out in the arena?** The arena laptop may be slower than yours. Stop thinking at about 70 to 80% of `time_limit` and always keep a "best move so far".

**Can I print debug output?** Yes. Prints are shown in your terminal and never interfere with the game.

**Can I use AI tools?** Yes, AI tools (ChatGPT, Claude, Copilot, ...) are allowed. But both team members must understand your bot: winning teams take a short viva on their bot's algorithm before results are final, and a team that can't explain it may be disqualified. Describe your approach in `my_bot/README.md`.

**Something's broken in the kit?** Ask on the [WhatsApp community](https://chat.whatsapp.com/LjkQDEOALL2CFDgPQYahcP).
