from collections import Counter


class Solution:
    def firstUniqChar(self, s: str) -> int:
        counts = Counter(s)

        for idx, ch in enumerate(s):
            if counts[ch] == 1:
                return idx

        return -1