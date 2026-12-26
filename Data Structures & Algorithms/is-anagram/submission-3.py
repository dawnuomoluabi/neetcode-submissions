class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        n = len(s)
        m = len(t)
        if n != m:
            return False

        s_chars =  {}
        t_chars = {}
        for i in s:
            if i in s_chars:
                s_chars[i] += 1
            else:
                s_chars[i] = 1
        
        for j in t:
            if j in t_chars:
                t_chars[j] += 1
            else:
                t_chars[j] = 1

        for char, count in s_chars.items():
            if char in t_chars and t_chars[char] != count:
                return False
            if char not in t_chars:
                return False
        return True
