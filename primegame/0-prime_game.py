#!/usr/bin/python3

"""this is documented"""


def isWinner(x, nums):
    """get the winner"""
    if x <= 0 or not nums:
        return None

    i = 0
    ben_wins = 0
    while i < x and i < len(nums):
        arr = [i for i in range(2, nums[i] + 1)]
        primes = 0
        while arr:
            next_prime = arr[0]
            multiple = next_prime
            while multiple <= nums[i]:
                if multiple in arr:
                    arr.remove(multiple)
                multiple += next_prime
            primes += 1
        if primes % 2 == 0:
            ben_wins += 1
        i += 1

    if ben_wins > x / 2:
        return "Ben"
    if ben_wins == x // 2:
        return None
    return "Maria"
