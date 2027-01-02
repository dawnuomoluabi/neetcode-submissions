class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # linear scan of array
        # for num at index i, diff = target - num 
        # seen {number weve seen -> its index} 
        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i
