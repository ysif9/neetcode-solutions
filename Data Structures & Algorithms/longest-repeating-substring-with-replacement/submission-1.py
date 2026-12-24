from collections import Counter

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq = Counter()
        l = 0
        result = 0

        for r in range(len(s)):
            freq[s[r]] += 1

            while (r - l + 1) - max(freq.values()) > k:
                freq[s[l]]-=1
                l+=1

            result=max((r-l+1),result)

        return result