class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_s = sorted(s)
        sorted_t = sorted(t)
        n = len(sorted_s)
        m = len(sorted_t)
        if n != m:
            return False
        for i in range(n):
            if sorted_s[i] != sorted_t[i]:
                return False
        return True        