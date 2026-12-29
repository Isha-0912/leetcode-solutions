class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        return self.subarray(nums,k) - self.subarray(nums,k-1)
    def subarray(self, nums: list[int],k:int) -> int:
        n = len(nums)
        i = 0
        map = {}
        count = 0
        for j in range(n):
            map[nums[j]] = map.get(nums[j],0)+1
            while(len(map) > k):
                map[nums[i]] = map[nums[i]]-1
                if map[nums[i]] == 0:
                    map.pop(nums[i])
                i+=1
            count += j-i
        return count