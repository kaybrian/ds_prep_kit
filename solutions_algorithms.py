"""Reference solutions — algorithms & data structures. Peek only after trying."""

from collections import Counter


def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return []


def most_frequent(xs):
    c = Counter(xs)
    best = max(c.values())
    return min(k for k, v in c.items() if v == best)   # tie -> smallest element


def max_window_sum(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


def max_subarray(nums):
    best = cur = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def is_anagram(s, p):
    return Counter(s) == Counter(p)


def binary_search(arr, target):
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def merge_intervals(intervals):
    if not intervals:
        return []
    ivs = sorted(intervals, key=lambda iv: iv[0])
    merged = [list(ivs[0])]
    for s, e in ivs[1:]:
        if s <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], e)
        else:
            merged.append([s, e])
    return merged


def fib_dp(n):
    if n < 2:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def valid_parentheses(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


def product_except_self(nums):
    n = len(nums)
    out = [1] * n
    prefix = 1
    for i in range(n):
        out[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        out[i] *= suffix
        suffix *= nums[i]
    return out


def move_zeros(nums):
    non_zero = [x for x in nums if x != 0]
    return non_zero + [0] * (len(nums) - len(non_zero))


def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


def first_unique_char(s):
    counts = Counter(s)
    for i, ch in enumerate(s):
        if counts[ch] == 1:
            return i
    return -1


def group_anagrams(words):
    groups = {}
    for w in words:
        groups.setdefault("".join(sorted(w)), []).append(w)
    out = [sorted(g) for g in groups.values()]
    return sorted(out, key=lambda g: g[0])


def longest_consecutive(nums):
    seen = set(nums)
    best = 0
    for x in seen:
        if x - 1 in seen:          # not a run start
            continue
        length = 1
        while x + length in seen:
            length += 1
        best = max(best, length)
    return best


def climbing_stairs(n):
    a, b = 1, 1                    # ways(0), ways(1)
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def min_coins(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for amt in range(1, amount + 1):
        for c in coins:
            if c <= amt and dp[amt - c] + 1 < dp[amt]:
                dp[amt] = dp[amt - c] + 1
    return dp[amount] if dp[amount] != INF else -1


def rotate_array(nums, k):
    n = len(nums)
    k %= n
    return nums[-k:] + nums[:-k] if k else list(nums)


def top_k_frequent(xs, k):
    c = Counter(xs)
    ranked = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))
    return [val for val, _ in ranked[:k]]


def compress_string(s):
    if not s:
        return s
    parts = []
    run_char, run_len = s[0], 1
    for ch in s[1:]:
        if ch == run_char:
            run_len += 1
        else:
            parts.append(f"{run_char}{run_len}")
            run_char, run_len = ch, 1
    parts.append(f"{run_char}{run_len}")
    encoded = "".join(parts)
    return encoded if len(encoded) < len(s) else s
