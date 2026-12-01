#!/usr/bin/python3

"""this is documented"""


def isWinner(x, nums):
    """get the winner"""
    if x <= 0 or not nums:
        return None

    rounds = min(x, len(nums))
    max_number = max(nums)

    sieve = [1] * max(2, max_number + 1)
    sieve[0] = sieve[1] = 0

    for i in range(2, max_number // 2 + 1):
        if sieve[i] == 1:
            for j in range(i * i, max_number + 1, i):
                sieve[j] = 0

    maria_wins = 0
    ben_wins = 0

    for num in nums[:rounds]:
        if (sum(sieve[:num + 1]) % 2 == 0):
            ben_wins += 1
        else:
            maria_wins += 1

    if ben_wins > maria_wins:
        return "Ben"
    if maria_wins > ben_wins:
        return "Maria"
    return None
