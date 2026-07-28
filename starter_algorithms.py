"""
ALGORITHMS & DATA STRUCTURES  --  fill in, then run:  python run_tests.py

Aim for the target complexity in the docstring, not just a correct answer --
that's usually what the hidden performance test cases check.
"""


def two_sum(nums, target):
    """Return [i, j] (i < j) of the two indices whose values sum to target.

    Assume exactly one solution exists. Aim for O(n) using a hash map.
    Example: nums=[2, 7, 11, 15], target=9 -> [0, 1]
    """
    raise NotImplementedError


def most_frequent(xs):
    """Return the most frequently occurring element.

    On a tie, return the SMALLEST such element (so the answer is unique).
    Example: [1, 1, 2, 2] -> 1
    """
    raise NotImplementedError


def max_window_sum(nums, k):
    """Maximum sum of any contiguous subarray of length exactly k.

    Aim for O(n) with a sliding window (assume 1 <= k <= len(nums)).
    """
    raise NotImplementedError


def max_subarray(nums):
    """Maximum sum of any non-empty contiguous subarray (Kadane's algorithm).

    Must handle all-negative inputs. O(n).
    Example: [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6
    """
    raise NotImplementedError


def is_anagram(s, p):
    """Return True iff strings s and p are anagrams of each other."""
    raise NotImplementedError


def binary_search(arr, target):
    """arr is sorted ascending. Return the index of target, or -1 if absent.

    Aim for O(log n).
    """
    raise NotImplementedError


def merge_intervals(intervals):
    """Merge overlapping intervals.

    Input is a list of [start, end]. Return the merged, non-overlapping
    intervals sorted by start, each as a [start, end] list.
    Example: [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
    """
    raise NotImplementedError


def fib_dp(n):
    """Return the nth Fibonacci number with fib(0)=0, fib(1)=1.

    Use an iterative/DP approach (O(n) time, O(1) space).
    """
    raise NotImplementedError


def valid_parentheses(s):
    """Return True iff every bracket in s closes correctly ((), [], {}).

    Classic stack problem. O(n).
    Example: "([]{})" -> True,  "(]" -> False,  "(((" -> False
    """
    raise NotImplementedError


def product_except_self(nums):
    """Return a list where out[i] = product of all elements except nums[i].

    O(n) and NO division: use a prefix-products pass and a suffix pass.
    Example: [1, 2, 3, 4] -> [24, 12, 8, 6]
    """
    raise NotImplementedError


def move_zeros(nums):
    """Return a new list with all zeros moved to the end, other elements
    keeping their relative order. O(n).
    Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]
    """
    raise NotImplementedError


def missing_number(nums):
    """nums contains n distinct numbers from 0..n with exactly one missing.
    Return the missing one. O(n), O(1) space (sum formula or XOR).
    Example: [3, 0, 1] -> 2
    """
    raise NotImplementedError


def first_unique_char(s):
    """Return the index of the first non-repeating character, or -1.

    Two passes with a count map. O(n).
    Example: "leetcode" -> 0,  "aabb" -> -1
    """
    raise NotImplementedError


def group_anagrams(words):
    """Group words that are anagrams of each other.

    Return a list of groups; sort the words inside each group, and sort the
    groups by their first word (so the output is deterministic).
    Example: ["eat","tea","tan","ate","nat","bat"]
          -> [["ate","eat","tea"], ["bat"], ["nat","tan"]]
    """
    raise NotImplementedError


def longest_consecutive(nums):
    """Length of the longest run of consecutive integers in nums.

    Aim for O(n) with a set (only start counting at run starts).
    Example: [100, 4, 200, 1, 3, 2] -> 4   (1,2,3,4)
    """
    raise NotImplementedError


def climbing_stairs(n):
    """Number of distinct ways to climb n stairs taking 1 or 2 steps.

    DP (it's Fibonacci in disguise). climbing_stairs(1)=1, (2)=2, (5)=8.
    """
    raise NotImplementedError


def min_coins(coins, amount):
    """Fewest coins needed to make `amount` (unlimited supply of each coin).

    Classic bottom-up DP over amounts. Return -1 if impossible.
    Example: coins=[1,2,5], amount=11 -> 3   (5+5+1);  coins=[2], 3 -> -1
    """
    raise NotImplementedError


def rotate_array(nums, k):
    """Return the list rotated to the RIGHT by k steps (k may exceed len).

    Example: [1,2,3,4,5,6,7], k=3 -> [5,6,7,1,2,3,4]
    """
    raise NotImplementedError


def top_k_frequent(xs, k):
    """Return the k most frequent elements, most frequent first.

    Break frequency ties by preferring the SMALLER element. Return a list.
    Example: [1,1,1,2,2,3], k=2 -> [1, 2]
    """
    raise NotImplementedError


def compress_string(s):
    """Run-length encode: "aabcccccaaa" -> "a2b1c5a3".

    If the encoding is not strictly shorter than s, return s unchanged.
    Example: "abc" -> "abc" (encoding "a1b1c1" would be longer)
    """
    raise NotImplementedError
