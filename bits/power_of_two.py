def is_power_of_two(n):
    return n > 0 and (n & (n - 1)) == 0


if __name__ == '__main__':
    assert is_power_of_two(16) is True
    assert is_power_of_two(18) is False
    print('ok')
