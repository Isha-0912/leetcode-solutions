class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        n = len(nums)
        currMin = 0
        currMax = 0
        minSum = nums[0]
        maxSum = nums[0]
        for i in range(n):
            currMax= max(currMax+nums[i],nums[i])
            currMin = min(currMin+nums[i],nums[i])
            maxSum = max(maxSum,currMax)
            minSum = min(currMin,minSum)
        return max(maxSum , abs(minSum))