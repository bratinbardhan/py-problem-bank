def permute(nums):
    res = []
    def bt(path, used):
        if len(path) == len(nums):
            res.append(path[:])
            return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True
                path.append(x)
                bt(path, used)
                path.pop()
                used[i] = False
    bt([], [False] * len(nums))
    return res


if __name__ == '__main__':
    assert len(permute([1, 2, 3])) == 6
    print('ok')
