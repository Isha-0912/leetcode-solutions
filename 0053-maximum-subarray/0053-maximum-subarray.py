class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        n = len(nums)
        curr = nums[0]
        maxSum = nums[0]
        for i in range(1,n):
            curr = max(curr+nums[i],nums[i])
            maxSum = max(curr,maxSum)
        return maxSum