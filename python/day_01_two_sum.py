"""
Day 1 (2026-12-23) — Two Sum

Problem:
    Given a list of numbers and a target, return the indices of the
    two numbers that add up to the target. Assume exactly one answer
    exists, and the same element cannot be used twice.

Example:
    two_sum([2, 7, 11, 15], 9) -> [0, 1]   because 2 + 7 = 9

Approach (hash map, one pass):
    The slow way checks every pair: O(n^2).
    The fast way remembers numbers we have already seen in a dict.
    For each number x, the partner we need is (target - x).
    If that partner is already in the dict, we found the pair.
    Otherwise, store x with its index and move on.

    Time:  O(n) — one pass through the list
    Space: O(n) — the dict can hold up to n numbers
"""


def two_sum(nums, target):
    seen = {}  # value -> index of that value
    for i, x in enumerate(nums):
        partner = target - x
        if partner in seen:
            return [seen[partner], i]
        seen[x] = i
    return []  # no pair found (problem guarantees one exists)


if __name__ == "__main__":
    # Self-checks
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    print("two_sum: all checks passed")
    print("Example:", two_sum([2, 7, 11, 15], 9))
