class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        sLen = len(s)
        pLen = len(p)
        res = []
        if(pLen > sLen):
            return []
        p_map = {}
        s_map = {}
        for ch in p:
            p_map[ch] = p_map.get(ch,0)+1
        i = 0
        for j in range(sLen):
            s_map[s[j]] = s_map.get(s[j],0)+1
            if j-i+1 > len(p):
                s_map[s[i]] = s_map[s[i]] - 1
                if s_map[s[i]] == 0:
                    s_map.pop(s[i])
                i+=1
            if j-i+1 == pLen and s_map == p_map:
                res.append(i)
        return res