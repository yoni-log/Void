import json
import os
import random

_dir = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_dir, "chunks.json")) as f:
    CHUNKS = json.load(f)


def pick_chunk_for_distance(distance):
    if distance < 2000:
        pool = [c for c in CHUNKS if c["difficulty"] <= 2]
    elif distance < 5000:
        pool = [c for c in CHUNKS if c["difficulty"] <= 3]
    else:
        pool = list(CHUNKS)

    weights = []
    for c in pool:
        d = c["difficulty"]
        if d == 4:
            w = 0.5
        elif distance < 2000:
            w = 2.0 if d == 1 else 1.0
        elif distance < 5000:
            w = 0.5 if d == 1 else (2.0 if d == 2 else 1.5)
        else:
            w = 0.2 if d == 1 else (0.5 if d == 2 else 3.0)
        weights.append(w)

    return random.choices(pool, weights=weights, k=1)[0]
