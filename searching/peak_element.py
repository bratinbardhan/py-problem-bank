def find_peak(nums):
    l, r = 0, len(nums) - 1
    while l < r:
        m = (l + r) // 2
        if nums[m] < nums[m + 1]:
            l = m + 1
        else:
            r = m
    return l


if __name__ == '__main__':
    idx = find_peak([1, 2, 3, 1])
    assert idx == 2
    print('ok')
