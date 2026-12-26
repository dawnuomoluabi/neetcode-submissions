class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if  len(s) != len(t):
        #     return False

        # s_chars, t_chars =  {}, {}
        # for i in s:
        #     s_chars[i] = 1 + s_chars.get(i, 0)
  
        # for j in t:
        #     t_chars[j] = 1 + t_chars.get(j, 0)

        # for char in s_chars:
        #     if s_chars[char] != t_chars.get(char, 0):
        #         return False
        # return True

        return Counter(s) == Counter(t)
