import numpy as np
import random

def create_cube():
    return np.arange(54)

import numpy as np

FACES = "URFDLB"
GEOM = {
    "U": ((0, 1, 0), (1, 0, 0), (0, 0, 1)),
    "R": ((1, 0, 0), (0, 0, -1), (0, -1, 0)),
    "F": ((0, 0, 1), (1, 0, 0), (0, -1, 0)),
    "D": ((0, -1, 0), (1, 0, 0), (0, 0, -1)),
    "L": ((-1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "B": ((0, 0, -1), (-1, 0, 0), (0, -1, 0)),
}

def build_moves():
    stickers = []  # (cubie position, facing direction) for indices 0..53
    for f in FACES:
        n, r, d = map(np.array, GEOM[f])
        for row in (-1, 0, 1):
            for col in (-1, 0, 1):
                stickers.append((n + col * r + row * d, n))
    index = {(tuple(p), tuple(n)): i for i, (p, n) in enumerate(stickers)}

    moves = {}
    for f in FACES:
        axis = np.array(GEOM[f][0])
        rot = lambda v: axis * (axis @ v) - np.cross(axis, v)
        perm = np.arange(54)
        for old, (p, n) in enumerate(stickers):
            if p @ axis == 1:
                perm[index[tuple(rot(p)), tuple(rot(n))]] = old
        moves[f] = perm
        moves[f + "'"] = np.argsort(perm)
        moves[f + "2"] = perm[perm]
    return moves

MOVES = build_moves()
SOLVED = np.arange(54, dtype=np.uint8)

def parse_algorithm(state, sequence):
    for m in sequence.split():
        state = state[..., MOVES[m]]
    return state

def one_hot(state):
    return np.eye(6, dtype=np.float32)[state // 9].reshape(*state.shape[:-1], 324)

def shuffle_cube(cube, seed, length, print_seq=False):
    seq = []
    prev_move = "_"
    names = list(MOVES)
    rng = random.Random(seed)
    for i in range(length):
        move = rng.choice(names)
        while move[0] == prev_move[0]:
            move = rng.choice(names)
        seq.append(move)
        prev_move = move

    moves = " ".join(seq)
    if print_seq:
        print(moves)
    
    return parse_algorithm(cube, moves)
    
