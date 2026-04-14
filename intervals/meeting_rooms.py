def min_rooms(intervals):
    events = []
    for s, e in intervals:
        events.append((s, 1))
        events.append((e, -1))
    events.sort()
    cur = best = 0
    for _, delta in events:
        cur += delta
        best = max(best, cur)
    return best


if __name__ == '__main__':
    assert min_rooms([(0, 30), (5, 10), (15, 20)]) == 2
    print('ok')
