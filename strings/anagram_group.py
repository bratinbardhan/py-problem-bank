from collections import defaultdict

def group_anagrams(words):
    buckets = defaultdict(list)
    for w in words:
        buckets[''.join(sorted(w))].append(w)
    return list(buckets.values())
