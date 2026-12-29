class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l = 0
        r = len(numbers) - 1
        while l < r:
            total = numbers[l] + numbers[r] 
            diff = target - total
            if diff == 0:
                return [l+1, r+1]
            elif diff < 0:
                r -= 1
            else:
                l += 1

        return [l+1, r+1]