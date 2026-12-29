class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        s = sorted(intervals, key=lambda x: x[0])
        res = [s[0]]
        for i in range(1, len(s)):
            start = res[-1][0]
            end = res[-1][1]
            if s[i][0] <= end:
                res[-1][1] = max(end, s[i][1])
            elif s[i][0] > start:
                res.append(s[i])
        return res