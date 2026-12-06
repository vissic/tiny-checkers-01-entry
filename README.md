# tiny-checkers entry

A checkers (English draughts) engine in under 4,096 bytes of standard-library Python,
for the make.fun tiny-checkers competition. `main.py` is the whole engine:
bitboard move generation, PVS search with transposition table, a compressed
NNUE-style evaluation inlined in the file's own bytes, exact small-endgame
solving, and adaptive per-move node budgeting.
