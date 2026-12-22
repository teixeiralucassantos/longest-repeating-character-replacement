import random
from collections import Counter

from longest_repeating_character_replacement import longest_repeating_character_replacement as lrcr


def _brute_force(s, k):
    n = len(s)
    best = 0
    for i in range(n):
        for j in range(i, n):
            substring = s[i : j + 1]
            counts = Counter(substring)
            max_count = max(counts.values())
            if len(substring) - max_count <= k:
                best = max(best, len(substring))
    return best


class TestKnownExamples:
    def test_a_classic_example(self):
        assert lrcr("ABAB", 2) == 4

    def test_another_classic_example(self):
        assert lrcr("AABABBA", 1) == 4

    def test_an_empty_string(self):
        assert lrcr("", 0) == 0

    def test_a_single_character_with_no_replacements_allowed(self):
        assert lrcr("A", 0) == 1

    def test_already_all_the_same_character(self):
        assert lrcr("AAAA", 0) == 4


class TestRandomStressAgainstBruteForce:
    def test_many_random_strings_and_k_values_match_an_exhaustive_scan(self):
        """The core correctness property: the sliding window's
        answer must match a brute-force scan checking every
        possible substring directly against the "window size minus
        its most frequent character's count <= k" criterion -
        confirming the window's monotonic-growth property (it only
        shrinks when it must) still finds the true maximum, not
        just a locally-maximal one."""
        rng = random.Random(1)
        for _ in range(150):
            s = "".join(rng.choice("AB") for _ in range(rng.randint(0, 10)))
            k = rng.randint(0, 3)
            assert lrcr(s, k) == _brute_force(s, k)
