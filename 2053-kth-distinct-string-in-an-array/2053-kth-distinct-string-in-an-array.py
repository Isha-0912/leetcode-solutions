class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        map = {}
        for a in arr:
            map[a] = map.get(a,0)+1
        for s in arr:
            if map[s] == 1:
                k-=1
                if k==0:
                    return s
        return ""