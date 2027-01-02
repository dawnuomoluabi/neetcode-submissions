class Solution:
    def longestPalindrome(self, s: str) -> int:
    # 1. len(s) - even 2n
    # 2. len(s) - odd 2n + m
    # 3. len(s) = 1 -> 1
        if len(s) == 1:
            return 1
        counts = Counter(s)
        length = 0
        odd = 0
        print(counts)
        for count in counts.values():
            if count % 2 == 0:                
                length += count
            else:
                if length % 2 == 1:
                    length += count -1
                else:
                    length += count  
        return length