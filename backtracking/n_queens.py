def count_n_queens(n):
    cols, d1, d2 = set(), set(), set()
    ans = 0
    def bt(r):
        nonlocal ans
        if r == n:
            ans += 1
            return
        for c in range(n):
            if c in cols or (r - c) in d1 or (r + c) in d2:
                continue
            cols.add(c); d1.add(r - c); d2.add(r + c)
            bt(r + 1)
            cols.remove(c); d1.remove(r - c); d2.remove(r + c)
    bt(0)
    return ans


if __name__ == '__main__':
    assert count_n_queens(4) == 2
    assert count_n_queens(8) == 92
    print('ok')
