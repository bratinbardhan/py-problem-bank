def prefix_fn(pat):
    pi = [0] * len(pat)
    j = 0
    for i in range(1, len(pat)):
        while j > 0 and pat[i] != pat[j]:
            j = pi[j - 1]
        if pat[i] == pat[j]:
            j += 1
            pi[i] = j
    return pi

def kmp_find(text, pat):
    if not pat:
        return 0
    pi = prefix_fn(pat)
    j = 0
    for i, ch in enumerate(text):
        while j > 0 and ch != pat[j]:
            j = pi[j - 1]
        if ch == pat[j]:
            j += 1
            if j == len(pat):
                return i - j + 1
    return -1


if __name__ == '__main__':
    assert kmp_find('abxabcabcaby', 'abcaby') == 6
    assert kmp_find('hello', 'xyz') == -1
    print('ok')
