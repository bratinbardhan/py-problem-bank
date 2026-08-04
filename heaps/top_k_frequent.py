from collections import Counter
import heapq

def top_k_freq(nums, k):
    counts = Counter(nums)
    return [val for val, _ in heapq.nlargest(k, counts.items(), key=lambda p: p[1])]


if __name__ == '__main__':
    assert set(top_k_freq([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    print('ok')
