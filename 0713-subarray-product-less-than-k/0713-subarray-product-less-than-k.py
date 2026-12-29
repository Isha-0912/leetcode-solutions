class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        n = len(nums)
        i = 0
        prod = 1
        ans = 0
        for j in range(n):
            prod *= nums[j]
            while(prod >= k and i<=j):
                prod/=nums[i]
                i+=1
            ans +=j-i+1
        return ans