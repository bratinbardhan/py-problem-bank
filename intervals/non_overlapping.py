def min_removals(intervals):
    if not intervals:
        return 0
    intervals = sorted(intervals, key=lambda x: x[1])
    end = intervals[0][1]
    removed = 0
    for s, e in intervals[1:]:
        if s < end:
            removed += 1
        else:
            end = e
    return removed


if __name__ == '__main__':
    assert min_removals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    print('ok')
