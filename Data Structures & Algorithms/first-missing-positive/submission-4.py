class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        i = 0
        while i < len(nums):
            while 1 <= nums[i] <= len(nums) and nums[i] != nums[nums[i] -1]:
                num_at_dest = nums[nums[i] -1]
                nums[nums[i] - 1] = nums[i]
                nums[i] = num_at_dest
            i+= 1
        for k, n in enumerate(nums):
            if k + 1 != n:
                return k+1
        return len(nums) + 1