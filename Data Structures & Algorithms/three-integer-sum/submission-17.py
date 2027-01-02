class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort array
        # for each num in nums: - find the two numbers in nums that add up to -(num) since num + (-num) = 0
        # use 2 pointers at each end of the sorted array [-1, 0, 1, 2, -1, -4] -> [-4, -1, -1, 0, 1, 2]
        #  A + B + C = 0
        # outer loop - fix -A
        # inner loop - find A

        # Sort nums in place to improve space complexity
        nums.sort()
        res = [] # list of lists
        i = 0
        while i < len(nums)-2:
            if i > 0 and nums[i] == nums[i-1]:
                i += 1
                continue
            target = -nums[i]
            l = i+1
            r = len(nums)-1
            while l < r:
                total = nums[l] + nums[r]
                if total == target:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l-1] == nums[l]:
                        l += 1
                elif total < target:
                    l += 1
                else:
                    r -= 1

            i += 1
        return res

