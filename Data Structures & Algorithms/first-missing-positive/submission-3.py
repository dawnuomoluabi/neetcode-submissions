class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = set(sorted(nums))
        smallest = 1
        while smallest in n:
            smallest += 1
        return smallest 
        