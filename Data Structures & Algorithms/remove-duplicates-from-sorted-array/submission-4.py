class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 1
        lastSeen = nums[0]
        while i < len(nums):
            if lastSeen == nums[i]:
                del nums[i]
                continue
            lastSeen = nums[i]
            i+=1
        return len(nums)