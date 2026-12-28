class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        num_map={}
        for i in range(n):
            complement = target-nums[i]
            if complement in num_map:
                return [num_map[complement]+1,i+1]
            num_map[nums[i]] = i