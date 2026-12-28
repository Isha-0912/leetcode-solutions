class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        maxVal = 0
        n = len(nums)
        for i in range(n):
            for j in range(n):
                if(i==j):
                    continue
                maxVal = max((nums[i]-1)*(nums[j]-1),maxVal)
        return maxVal