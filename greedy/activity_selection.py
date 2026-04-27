def max_activities(pairs):
    pairs = sorted(pairs, key=lambda x: x[1])
    picked = []
    last_end = -10**18
    for s, e in pairs:
        if s >= last_end:
            picked.append((s, e))
            last_end = e
    return picked
