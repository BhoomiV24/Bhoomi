class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        cur = 0
        total = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - ord("a")
            cur += i - last[idx]
            total += cur
            last[idx] = i

        return total
        