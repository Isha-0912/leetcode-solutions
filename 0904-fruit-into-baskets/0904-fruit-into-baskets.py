class Solution:
    def totalFruit(self, nums: list[int]) -> int:
        n = len(nums)
        i = 0
        map = {}
        count = 0
        for j in range(n):
            map[nums[j]] = map.get(nums[j],0)+1
            while(len(map) > 2):
                map[nums[i]] = map[nums[i]]-1
                if map[nums[i]] == 0:
                    map.pop(nums[i])
                i+=1
            count = max(count,j-i+1)
        return count