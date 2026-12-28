class Solution:
    def trap(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n-1
        lmax = height[l]
        rmax = height[r]
        area = 0
        while(l<r):
            if(lmax < rmax):
                l+=1
                lmax = max(height[l],lmax)
                area += lmax-height[l]
            else:
                r-=1
                rmax = max(height[r],rmax)
                area += rmax-height[r]
        return area