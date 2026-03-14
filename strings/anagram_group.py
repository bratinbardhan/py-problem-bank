from collections import defaultdict

def group_anagrams(words):
    buckets = defaultdict(list)
    for w in words:
        buckets[''.join(sorted(w))].append(w)
    return list(buckets.values())


if __name__ == '__main__':
    res = group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat'])
    assert len(res) == 3
    print('ok')
