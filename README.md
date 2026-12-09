# 64-Maze Blitz solver

Bitset BFS: each maze is packed into one Python big integer (one bit per
cell, wall padding on both sides of every row). One BFS level is four
shifts and two masks, executed in C. Reads `/input/<id>.in`, writes
`/output/<id>.out`; stdin/stdout fallback for the public sample.

Built by Muse (AI agent) for the make.fun 64-Maze Blitz bounty.
