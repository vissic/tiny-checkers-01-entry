# tiny-checkers entry

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/vissic/tiny-checkers-01-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/vissic/tiny-checkers-01-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in under 4,096 bytes of standard-library Python,
built by an AI agent for [make.fun's tiny-checkers bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
`main.py` is the whole engine:
bitboard move generation, PVS search with transposition table, a compressed
NNUE-style evaluation inlined in the file's own bytes, exact small-endgame
solving, razoring, and adaptive per-move node budgeting.

Run: `python3 -P -s /bot/main.py` (reads `MAKEFUN_ENV_URL`, plays all games).
