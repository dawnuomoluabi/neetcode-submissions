class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen = 0
        start = 0
        end = 0
        unique = set()
        while end < len(s):
            c = s[end] 
            if c in unique:
                maxLen = max(maxLen, len(unique))
                unique.remove(s[start])
                start += 1
                continue
            unique.add(c)
            end += 1
        return max(maxLen, len(unique))