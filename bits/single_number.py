def single_number(nums):
    acc = 0
    for x in nums:
        acc ^= x
    return acc


if __name__ == '__main__':
    assert single_number([4, 1, 2, 1, 2]) == 4
    print('ok')
