class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res =[]
        # We know that for any integers x, y, z, x+y+z = 0 if and only x+y = -z
        # Thus we can iterate through nums nested and then search to see if -(x+y) is in nums
        n = len(nums)
        nums.sort()
        i = 0
        while i < n -2:
            curr_x = nums[i]
            if i > 0 and curr_x == nums[i-1]:
                continue
            l = i+1
            r = n-1
            while l < r:
                total = curr_x + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                elif total == 0:
                    res.append([curr_x, nums[l], nums[r]])
                    while l < r and nums[l] == nums[l+1]:
                        l += 1
                    while l < r and nums[r] == nums[r-1]:
                        r -= 1
                    l += 1
                    r -= 1
            while i < n-1 and nums[i] == nums[i+1]:
                i+= 1
            i+=1
        return res