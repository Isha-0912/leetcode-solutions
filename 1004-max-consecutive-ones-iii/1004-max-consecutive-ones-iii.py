class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n = len(nums)
        zero_count = 0
        i=0
        maxCount = 0
        for j in range(n):
            if nums[j]==0 :
                zero_count+=1
            while  (zero_count > k):
                if nums[i]==0:
                    zero_count -= 1
                i+=1
            maxCount = max(j-i+1,maxCount)
        return maxCount