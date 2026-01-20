def sieve(n):
    if n < 2:
        return []
    prime = [True] * (n + 1)
    prime[0] = prime[1] = False
    p = 2
    while p * p <= n:
        if prime[p]:
            for m in range(p * p, n + 1, p):
                prime[m] = False
        p += 1
    return [i for i, ok in enumerate(prime) if ok]


if __name__ == '__main__':
    assert sieve(10) == [2, 3, 5, 7]
    assert sieve(1) == []
    print('ok')
