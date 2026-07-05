def combination_sum(cands, target):
    cands.sort()
    res = []
    def bt(start, rem, path):
        if rem == 0:
            res.append(path[:])
            return
        for i in range(start, len(cands)):
            if cands[i] > rem:
                break
            path.append(cands[i])
            bt(i, rem - cands[i], path)
            path.pop()
    bt(0, target, [])
    return res


if __name__ == '__main__':
    assert combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    print('ok')
