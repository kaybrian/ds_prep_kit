# algorithms statements. Markdown, keyed by (section, fn).

STATEMENTS = {

("algorithms", "two_sum"): """
The reconciliation job found a discrepancy of exactly $9, and you suspect
it's two ledger entries that together make that amount. Which two?
This is the most-asked interview question on the planet, and it's really a
question about **hash maps**.

**Task.** Given a list and a target, return `[i, j]` (i < j) — the indices of
the two values summing to target. Exactly one solution exists. Aim for
**O(n)**: one pass, storing seen values in a dict.

**Example.**
```text
nums=[2, 7, 11, 15], target=9  ->  [0, 1]     # 2 + 7
nums=[3, 2, 4],      target=6  ->  [1, 2]     # 2 + 4  (not 3+3!)
```

**Watch out.**
- The nested-loop O(n²) version passes small cases but is exactly what the
  question is testing you can avoid.
""",

("algorithms", "most_frequent"): """
Which product code appears most often in this batch of transactions? And if
two tie — pick a deterministic winner, because "either" is not an answer a
grader accepts.

**Task.** Return the most frequent element; on a tie return the **smallest**
such element.

**Example.**
```text
[1, 2, 2, 3, 3, 3, 3]  ->  3
[1, 1, 2, 2]           ->  1     # tie between 1 and 2 -> smaller
```

**Hint.** `collections.Counter`, find the max count, then `min()` over the
elements holding it.
""",

("algorithms", "max_window_sum"): """
Ops asks: which 3-day stretch had the highest total transaction volume? Naive
answer: recompute each window's sum — O(n·k). The sliding window does it in
one pass: add the entering day, drop the leaving one.

**Task.** Maximum sum of any contiguous subarray of length **exactly k**.
O(n), assume `1 <= k <= len(nums)`.

**Example.**
```text
nums=[2, 1, 5, 1, 3, 2], k=3  ->  9      # window [5, 1, 3]
```

**Watch out.**
- Seed with the first k elements, then slide: `window += nums[i] - nums[i-k]`.
""",

("algorithms", "max_subarray"): """
Daily P&L swings positive and negative. What was the best run — the contiguous
stretch of days with the highest total? This is Kadane's algorithm, the
classic "keep the running sum unless starting fresh beats it" trick.

**Task.** Maximum sum of any **non-empty** contiguous subarray. O(n).

**Example.**
```text
[-2, 1, -3, 4, -1, 2, 1, -5, 4]  ->  6      # [4, -1, 2, 1]
```

**Watch out.**
- All-negative input must work: `[-3, -1, -2] -> -1` (best single day). If
  your code returns 0 there, you initialised wrong.
""",

("algorithms", "is_anagram"): """
Fuzzy-matching customer names, you want a quick check: do two strings contain
exactly the same letters, rearranged?

**Task.** Return `True` iff s and p are anagrams of each other.

**Example.**
```text
("listen", "silent")  ->  True
("rat", "car")        ->  False
```

**Hint.** Compare character counts — `Counter(s) == Counter(p)` — or compare
`sorted(s)` to `sorted(p)`.
""",

("algorithms", "binary_search"): """
The account list is already sorted, and it's huge. Scanning it start-to-finish
to find one account is the thing interviews exist to catch. Halve the search
space each step instead.

**Task.** `arr` is sorted ascending. Return the index of `target`, or **-1**
if absent. O(log n).

**Example.**
```text
arr=[1, 3, 5, 7, 9], target=7  ->  3
arr=[1, 3, 5],       target=4  ->  -1
```

**Watch out.**
- The classic off-by-one: loop `while lo <= hi`, and move `lo = mid + 1` /
  `hi = mid - 1` — never just `mid`.
""",

("algorithms", "merge_intervals"): """
Each system-outage window is logged as `[start, end]`, and the windows
overlap. Compliance wants the actual downtime periods — overlaps merged.

**Task.** Merge overlapping intervals. Return the merged, non-overlapping
intervals sorted by start, each as a `[start, end]` list.

**Example.**
```text
[[1,3], [2,6], [8,10], [15,18]]  ->  [[1,6], [8,10], [15,18]]
```

**Watch out.**
- Sort by start first; then an interval merges if its start <= the current
  merged end. Touching counts: `[1,3],[3,5] -> [1,5]`.
""",

("algorithms", "fib_dp"): """
The warm-up dynamic-programming question: Fibonacci, but they're watching
*how* you compute it. The naive recursion is exponential; the DP insight is
that you only ever need the last two values.

**Task.** Return the nth Fibonacci number, `fib(0)=0, fib(1)=1`, iteratively —
O(n) time, **O(1) space**.

**Example.**
```text
fib_dp(10)  ->  55
fib_dp(0)   ->  0
```

**Watch out.**
- Handle n=0 and n=1 before the loop.
""",

("algorithms", "valid_parentheses"): """
You're validating expressions before they hit the rules engine — every
bracket that opens must close, in the right order. One stack, one pass.

**Task.** Return `True` iff every `()`, `[]`, `{}` in s closes correctly.

**Example.**
```text
"([]{})"  ->  True
"(]"      ->  False
"((("     ->  False    # opened but never closed
```

**Watch out.**
- Two failure modes: a closer that doesn't match the stack top, **and** a
  non-empty stack at the end. Both must return False.
""",

("algorithms", "product_except_self"): """
Each element out[i] should be the product of *everything else*. Easy with
division — but a zero in the data breaks that, so the question bans it.
The two-pass prefix/suffix trick is the expected answer.

**Task.** Return a list where `out[i]` = product of all elements except
`nums[i]`. **O(n), no division.**

**Example.**
```text
[1, 2, 3, 4]  ->  [24, 12, 8, 6]
```

**Hint.** Pass 1 (left→right): out[i] = product of everything before i.
Pass 2 (right→left): multiply in the product of everything after i.
""",

("algorithms", "move_zeros"): """
Sparse data: most readings are zero, the real values matter and their order
matters. Push the zeros to the back without disturbing the rest.

**Task.** Return a new list with all zeros at the end and every non-zero
element keeping its relative order. O(n).

**Example.**
```text
[0, 1, 0, 3, 12]  ->  [1, 3, 12, 0, 0]
```

**Hint.** Collect non-zeros, then pad with the right number of zeros.
""",

("algorithms", "missing_number"): """
The batch export was supposed to contain record IDs 0 through n — one file
each — but one is missing. Find it without sorting anything.

**Task.** `nums` holds n distinct numbers from 0..n with exactly one missing;
return it. O(n) time, **O(1) extra space** (sum formula or XOR).

**Example.**
```text
[3, 0, 1]  ->  2
```

**Hint.** The IDs 0..n sum to `n*(n+1)/2`; subtract what you actually got.
""",

("algorithms", "first_unique_char"): """
In a stream of event codes, the first code that appears exactly once marks
where processing diverged. Find it fast.

**Task.** Return the **index** of the first non-repeating character in s, or
-1 if every character repeats.

**Example.**
```text
"leetcode"  ->  0      # 'l' never repeats
"aabb"      ->  -1
```

**Hint.** Two passes: count characters, then scan for the first with count 1.
""",

("algorithms", "group_anagrams"): """
Cleaning merchant names, you notice clusters that are letter-for-letter
rearrangements of each other. Group them — with deterministic output, because
graders don't accept "any order".

**Task.** Group words that are anagrams. Sort the words **inside** each group,
and sort the groups by their first word. Return a list of lists.

**Example.**
```text
["eat","tea","tan","ate","nat","bat"]
->  [["ate","eat","tea"], ["bat"], ["nat","tan"]]
```

**Hint.** The canonical key for a word is `"".join(sorted(word))` — anagrams
share it. Bucket by key in a dict.
""",

("algorithms", "longest_consecutive"): """
Customer activity days are logged as unordered integers. Retention wants the
longest **streak** — consecutive days of activity — and the dataset is too big
to sort (that's the story; the real point is the O(n) set trick).

**Task.** Length of the longest run of consecutive integers. **O(n)** using a
set: only start counting from numbers that begin a run (x where x-1 isn't
present).

**Example.**
```text
[100, 4, 200, 1, 3, 2]  ->  4      # the run 1,2,3,4
```

**Watch out.**
- If you count from *every* element instead of run-starts, you're O(n²) — the
  exact trap this question sets.
""",

("algorithms", "climbing_stairs"): """
A process can advance in steps of 1 or 2. How many distinct paths reach step
n? Count a few by hand and a familiar pattern appears — this is the gateway
dynamic-programming question.

**Task.** Return the number of distinct ways to climb n stairs taking 1 or 2
steps at a time. `climbing_stairs(1)=1, (2)=2`.

**Example.**
```text
n=5  ->  8
# e.g. 1+1+1+1+1, 1+2+2, 2+1+2, ...
```

**Hint.** ways(n) = ways(n-1) + ways(n-2). It's Fibonacci wearing a hat.
""",

("algorithms", "min_coins"): """
The till holds notes of fixed denominations and you owe a customer exact
change. Fewest notes possible — and greedy fails here (try coins {1, 3, 4}
for amount 6: greedy says 4+1+1, the answer is 3+3). That's why this is a
**DP** question.

**Task.** Fewest coins to make `amount` (unlimited supply of each
denomination). Return **-1** if it can't be made. Bottom-up DP over amounts
0..amount.

**Example.**
```text
coins=[1, 2, 5], amount=11  ->  3      # 5 + 5 + 1
coins=[2],       amount=3   ->  -1
```

**Hint.** `dp[a] = 1 + min(dp[a - c])` over coins c that fit; `dp[0] = 0`.
""",

("algorithms", "rotate_array"): """
The scheduler's day queue wrapped around: the last k entries actually belong
at the front. Rotate the list right by k — where k might be bigger than the
list itself.

**Task.** Return the list rotated **right** by k steps.

**Example.**
```text
[1,2,3,4,5,6,7], k=3  ->  [5,6,7,1,2,3,4]
```

**Watch out.**
- `k %= len(nums)` first — k can exceed the length, and k=0 must return the
  list unchanged. Slicing does the rest: `nums[-k:] + nums[:-k]`.
""",

("algorithms", "top_k_frequent"): """
Support wants the k most common complaint codes this month, most common
first — with ties broken deterministically so the report is stable
week to week.

**Task.** Return the k most frequent elements, most frequent first; break
frequency ties by preferring the **smaller** element.

**Example.**
```text
[1,1,1,2,2,3], k=2  ->  [1, 2]
[4,4,1,1],     k=1  ->  [1]        # tie on count -> smaller value
```

**Hint.** Sort `Counter` items by `(-count, value)` and take the first k.
""",

("algorithms", "compress_string"): """
You're archiving long status strings full of repeated characters. Run-length
encoding shrinks them — but only publish the encoded form when it's actually
smaller.

**Task.** Run-length encode: `"aabcccccaaa" -> "a2b1c5a3"`. If the encoding
is **not strictly shorter**, return the original string unchanged.

**Example.**
```text
"aabcccccaaa"  ->  "a2b1c5a3"
"abc"          ->  "abc"        # "a1b1c1" would be longer
```

**Watch out.**
- Compare lengths at the end — the early-exit is part of the spec.
- Empty string returns empty.
""",
}
