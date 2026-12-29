class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        n = len(nums)
        i = 0
        map = {}
        sum, maxSum =0,0
        for j in range(n):
            sum += nums[j]
            map[nums[j]] = map.get(nums[j],0)+1
            if(j-i+1 > k):
                sum -= nums[i]
                map[nums[i]] = map[nums[i]]-1
                if map[nums[i]] == 0:
                    map.pop(nums[i])
                i+=1
            if len(map) == k:
                maxSum = max(sum,maxSum)
        return maxSum