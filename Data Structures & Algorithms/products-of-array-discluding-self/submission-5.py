class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]
        pre = 1
        for i in range(1, len(nums)):
            pre *= nums[i-1]
            res.append(pre)
        suf = 1
        for j in range(len(nums)-2, -1, -1):
            suf *= nums[j+1]
            res[j] = res[j] * suf
        return res

