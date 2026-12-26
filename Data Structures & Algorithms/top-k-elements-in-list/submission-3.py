class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_freqs = {}
        top_n = [[] for i in range(len(nums) + 1)] # Index is the frequency of occurence ex. 4 appears 2 times, it will be at index 1
        for n in nums:
            num_freqs[n] = 1 + num_freqs.get(n, 0)
        for n, c in num_freqs.items():
            top_n[c].append(n)
        res = []
        for i in range(len(top_n)-1, 0, -1):
            for n in top_n[i]:
                res.append(n)
                if len(res) == k:
                    return res
    


        