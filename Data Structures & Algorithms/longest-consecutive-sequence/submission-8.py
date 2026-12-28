class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0: 
            return 0
        max_len = 0
        nums_set = set(nums)
        for n in nums_set:
            if n-1 not in nums_set: # we have identified the start of a sequence
                length = 1
                next_num = n+1
                while next_num in nums_set:    
                    length += 1
                    next_num += 1
                max_len = max(length, max_len)

        return max_len