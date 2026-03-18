def longest_unique_len(s):
    last = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best


if __name__ == '__main__':
    assert longest_unique_len('abcabcbb') == 3
    assert longest_unique_len('bbbbb') == 1
    print('ok')
