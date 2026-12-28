class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        return self.partition(nums,0,1,1,target)
    def partition(self,nums:List[int],idx:int,p1:int,p2:int,target:int)->bool:
        if p1>target or p2>target:
            return False
        if idx == len(nums):
            return p1 == target and p2 == target
        first = self.partition(nums,idx+1,p1*nums[idx],p2,target)
        second = self.partition(nums,idx+1,p1,p2*nums[idx],target)
        return first or second