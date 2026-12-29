class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        sum = 0
        ans = math.inf
        for j in range(n):
            sum += nums[j]
            while (sum >= target):
                ans = min(ans, j-i+1)
                sum -= nums[i]
                i+=1
        if ans == math.inf:
            return 0
        else:
            return ans