class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            l1 = self.palindrome(s,i,i)
            l2 = self.palindrome(s,i,i+1)
            ans += l1+l2
        return ans
    def palindrome (self, s:str, i:int, j:int)->int:
        n = len(s)
        count = 0
        while(i>=0 and j<n and s[i] == s[j]):
            count+=1
            i-=1
            j+=1
        return count