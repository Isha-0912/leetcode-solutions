class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        n =len(nums)
        currMax = 0
        currMin = 0
        maxSum  =nums[0]
        minSum = nums[0]
        totalSum = 0
        for i in range(n):
            totalSum += nums[i]
            currMax = max(nums[i],currMax+nums[i])
            currMin= min(nums[i],currMin+nums[i])
            maxSum = max(currMax , maxSum)
            minSum = min(currMin, minSum)
        if maxSum < 0:
            return maxSum
        else:
            return max(maxSum,totalSum - minSum)