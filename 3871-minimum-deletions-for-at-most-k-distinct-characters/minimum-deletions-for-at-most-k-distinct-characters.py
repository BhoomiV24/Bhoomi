from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values())
        excess = len(freqs) - k
        if excess <= 0:
            return 0
        return sum(freqs[:excess])
        