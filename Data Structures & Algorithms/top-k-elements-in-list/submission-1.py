class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        resMap = defaultdict(int)
        for i in nums:
            resMap[i] = resMap.get(i, 0) + 1
        sorted_resMap = dict(sorted(resMap.items(), key=lambda count: count[1], reverse=True))
        top_k = list(sorted_resMap.keys())[:k]
        return top_k