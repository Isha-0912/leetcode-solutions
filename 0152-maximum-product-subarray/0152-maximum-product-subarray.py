class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)
        minProd = nums[0]
        maxProd = nums[0]
        ans = nums[0]
        for i in range(1,n):
            if(nums[i] < 0):
                temp = maxProd
                maxProd = minProd
                minProd = temp
            minProd = min(minProd*nums[i],nums[i])
            maxProd = max(maxProd*nums[i],nums[i])
            ans = max(maxProd,ans)
        return ans
