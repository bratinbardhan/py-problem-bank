def subsets(nums):
    res = [[]]
    for x in nums:
        res += [cur + [x] for cur in res]
    return res


if __name__ == '__main__':
    assert len(subsets([1, 2, 3])) == 8
    print('ok')
