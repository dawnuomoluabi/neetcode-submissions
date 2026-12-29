class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # First assign negative nums to be 0 -- negative nums are outside of our solution space
        n = len(nums)
        for i in range(n):
            if nums[i] < 0:
                nums[i] = 0
        
        # Then mark values in our solution space as negative in the corresponding index (val in solution space -> nums idx-1)
        for j in range(n):
            value = abs(nums[j])
            if 1 <= value <= n:
                if nums[value-1] > 0:
                    nums[value - 1] *= -1  # set index value - 1 as -ve to show it exists somewhere in the array
                elif nums[value-1] == 0:
                    nums[value-1] = -1 * (n+1) # outside of our solution space

        # Iterate through solution space and nums. If k is not in nums, return k
        for k in range(1, n+1):
            if nums[k-1] >= 0:
                return k
        return n+1            
