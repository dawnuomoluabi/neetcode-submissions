class Solution:
    def longestPalindrome(self, s: str) -> int:
        # counter = defaultdict(int)
        # for c in s:
        #     counter[c] += 1
        counter = Counter(s)
        res = 0
        for v in counter.values():
            if res % 2 == 0:
                res += v
            else:
                if v % 2 == 0:
                    res += v
                else: 
                    res += v - 1
        return res