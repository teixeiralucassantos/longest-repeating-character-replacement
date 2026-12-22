"""Longest substring that can be turned into a single repeated
character using at most k replacements, built from scratch via a
sliding window: a window of length L is achievable exactly when
(characters in the window) - (count of its most frequent
character) <= k, since every character other than the most
frequent one would need to be replaced to make the whole window
uniform."""

from __future__ import annotations

from collections import Counter

__all__ = ["longest_repeating_character_replacement"]


def longest_repeating_character_replacement(s: str, k: int) -> int:
    """Returns the length of the longest substring of `s` that can
    be made entirely one repeated character by changing at most
    `k` of its characters.

    A sliding window `[left, right]` is expanded one character at
    a time, tracking a running count of each character inside it.
    Whenever the window's size minus its most frequent character's
    count exceeds `k` - meaning even replacing every non-majority
    character wouldn't be enough - the window shrinks from the
    left by one. Because the window only ever shrinks when it must
    and otherwise keeps growing, its length never decreases once
    it has reached a certain size; this is why the window never
    needs to shrink back further than one step at a time, and why
    tracking only the best *window size ever reached* (not
    necessarily the best one still valid at the very end) still
    gives the correct maximum answer.
    """
    counts: Counter[str] = Counter()
    left = 0
    max_count_in_window = 0
    best_length = 0

    for right, ch in enumerate(s):
        counts[ch] += 1
        max_count_in_window = max(max_count_in_window, counts[ch])

        window_size = right - left + 1
        if window_size - max_count_in_window > k:
            counts[s[left]] -= 1
            left += 1
        else:
            best_length = max(best_length, window_size)

    return best_length
