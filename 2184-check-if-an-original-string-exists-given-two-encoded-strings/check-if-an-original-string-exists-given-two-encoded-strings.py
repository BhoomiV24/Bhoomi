from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        def get_lengths(s: str, start: int):
            lengths = []
            val = 0
            k = start
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                lengths.append((val, k + 1))
                k += 1
            return lengths

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # Expand digit blocks on s1
            if i < n and s1[i].isdigit():
                for val, next_i in get_lengths(s1, i):
                    if dp(next_i, j, diff + val):
                        return True
                return False

            # Expand digit blocks on s2
            if j < m and s2[j].isdigit():
                for val, next_j in get_lengths(s2, j):
                    if dp(i, next_j, diff - val):
                        return True
                return False

            # Both are at letters (or one is at the end)
            if diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
                return False

            if diff > 0:
                # s1 has `diff` extra characters to match; consume one with s2[j]
                return j < m and dp(i, j + 1, diff - 1)
            else:
                # s2 has `-diff` extra characters to match; consume one with s1[i]
                return i < n and dp(i + 1, j, diff + 1)

        return dp(0, 0, 0)
        