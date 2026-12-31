class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        start = 0
        end = 0
        for i in range(n):
            l1 = self.palindrome(s,i,i)
            l2 = self.palindrome(s,i,i+1)
            l = max(l1,l2)
            if(l > end-start+1):
                start = i-(l-1)//2
                end = (l//2)+i
        return s[start:end+1]

    def palindrome(self,s:str,i:int,j:int) -> int:
        n = len(s)
        while(i>=0 and j<n):
            if s[i] != s[j]:
                break
            i-=1
            j+=1
        return j-i-1