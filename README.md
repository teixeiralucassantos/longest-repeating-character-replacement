# longest-repeating-character-replacement

Longest substring that can be turned into a single repeated
character using at most k replacements, built entirely from
scratch via a sliding window - O(n) time.

## Decisions worth knowing

- **A window of length L is achievable exactly when `(window
  size) - (count of its most frequent character) <= k`** - every
  character other than the most frequent one in the window would
  need to be replaced to make the whole window uniform, so that
  difference is exactly the number of replacements required.
- **The window never needs to shrink by more than one character at
  a time**, and its best-ever size is tracked rather than its size
  at the very end: once the window has reached a certain length, it
  only ever grows or holds steady from there (a shrink keeps the
  window the same size it just was, one step to the right) - so
  the maximum size ever reached during the whole scan is
  guaranteed to be the true answer, even though the window at the
  very last position might be smaller than that peak.
- **`max_count_in_window` is deliberately never decreased when the
  window shrinks**, even though it could become stale (the
  character it was tracking might have left the window). This is
  safe because an overly generous `max_count_in_window` can only
  ever make the window's validity check *more* permissive, never
  cause a truly invalid window to be accepted as the new best - and
  since the window's length never needs to exceed its previous
  best to find the right final answer, this simplification doesn't
  cost correctness.

## Usage

```python
from longest_repeating_character_replacement import longest_repeating_character_replacement

longest_repeating_character_replacement("ABAB", 2)     # 4
longest_repeating_character_replacement("AABABBA", 1)  # 4
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a DNA-sequence-
correction scenario, the classic textbook examples, an all-same-
character string, degenerate cases, and 150 random strings and k
values matched against a brute-force exhaustive substring scan.

- `test_many_random_strings_and_k_values_match_an_exhaustive_scan`
  is the strongest available correctness check - confirming the
  sliding window's "track the best size ever reached" approach
  finds the true maximum, not just a size that happens to be valid
  at the end of the scan.

## Known limitations

- This counts replacements as "change a character to match the
  window's majority character," which assumes any character can be
  freely changed to any other; it does not model a scenario where
  only certain character substitutions are allowed.
- Works over any iterable of hashable characters via Python's
  `Counter`, but is typically used with a small, fixed alphabet
  (like uppercase letters); very large alphabets don't change
  correctness but would make the per-character counting relatively
  more expensive.
