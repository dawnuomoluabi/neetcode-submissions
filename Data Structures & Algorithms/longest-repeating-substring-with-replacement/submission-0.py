class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        windowCount = [0] * 26
        start, end, maxlen = 0, 0, 0

        while end < len(s):
            # shrinking condition
            # while  (min number of replacements = ) window size - max frequency of occurance of any character > k
            c = s[end]
            windowCount[ord(c) - ord('A')] += 1
            while (end - start + 1) - max(windowCount) > k:
                windowCount[ord(s[start]) - ord('A')] -= 1
                start += 1
            maxlen = max(maxlen, end - start +1)
            end += 1
        return maxlen