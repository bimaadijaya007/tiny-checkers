# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bimaadijaya007/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bimaadijaya007/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine for English draughts in 4,064 bytes of Python,
built for make.fun's "The strongest checkers engine in 4 KB of
Python" bounty
([the bounty on make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201)).

`main.py` is the whole engine: full legal move generation (forced
captures, multi-jumps, crowning), negamax alpha-beta search with a
transposition table and capture extension under a fixed node budget,
and a material + piece-square evaluation. Deterministic, standard
library only, no model calls.

## How it runs

The engine is a program that talks HTTP to the game environment:

- It reads the env base URL from `MAKEFUN_ENV_URL`.
- `POST /game {}` returns the game in play; while the answer's
  status is `your_move`, it replies with
  `POST /move {"game": n, "move": "c3d4"}`, choosing one of the
  position's `legal_moves`.
- When `/game` answers `status: "done"`, the trial is over and the
  program exits.

## Layout

- `main.py` — the engine (≤ 4,096 bytes)
- `LICENSE` — MIT
