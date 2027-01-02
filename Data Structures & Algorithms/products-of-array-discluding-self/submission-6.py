class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
            # prefix products into output array prefix[i] = nums[i-1] * prefix[i-1]
            # suffix products to output array suffix[i] = nums[i+1] * suffix[i+1]
            output = [1] * len(nums) # [1, 1, 1, 1] 
            for i in range(1, len(nums)):
                output[i] = output[i-1] * nums[i-1]

            suffix_prod = 1
            for j in range(len(nums)-1, -1, -1):
                output[j] *= suffix_prod
                suffix_prod *= nums[j]

            return output