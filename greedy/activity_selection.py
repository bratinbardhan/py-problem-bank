def max_activities(pairs):
    pairs = sorted(pairs, key=lambda x: x[1])
    picked = []
    last_end = -10**18
    for s, e in pairs:
        if s >= last_end:
            picked.append((s, e))
            last_end = e
    return picked


if __name__ == '__main__':
    assert len(max_activities([(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)])) == 3
    print('ok')
