import math

def min_speed(piles, h):
    l, r = 1, max(piles)
    while l < r:
        m = (l + r) // 2
        hours = sum(math.ceil(p / m) for p in piles)
        if hours <= h:
            r = m
        else:
            l = m + 1
    return l


if __name__ == '__main__':
    assert min_speed([3, 6, 7, 11], 8) == 4
    print('ok')
