class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        n = len(nums)
        count = 0
        maxCount = 0
        for num in nums:
            count+=1
            if num == 0:
                count=0
            maxCount = max(count,maxCount)
        return maxCount