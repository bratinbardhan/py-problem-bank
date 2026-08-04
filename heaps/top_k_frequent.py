from collections import Counter
import heapq

def top_k_freq(nums, k):
    counts = Counter(nums)
    return [val for val, _ in heapq.nlargest(k, counts.items(), key=lambda p: p[1])]
