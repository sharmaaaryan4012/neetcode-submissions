class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        freq = {}
        maxCount = 0

        while right < len(s):
            freq[s[right]] = freq.get(s[right], 0) + 1

            while (right - left + 1) - max(freq.values()) > k:
                if freq[s[left]] > 0:
                    freq[s[left]] -= 1

                else:
                    del freq[s[left]]

                left += 1

            maxCount = max(maxCount, right - left + 1)
            right += 1

        return maxCount