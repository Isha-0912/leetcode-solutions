class Solution:
    def reverseVowels(self, s: str) -> str:
        s = list(s)
        n=len(s)
        i=0
        j=n-1
        s1 = "aeiouAEIOU"
        while(i<j):
            if s[i] in s1 and s[j] in s1:
                temp =s[i]
                s[i] = s[j]
                s[j] = temp
                i+=1
                j-=1
            elif (s[i] in s1):
                j-=1
            elif (s[j] in s1):
                i+=1
            else:
                i+=1
                j-=1
        return "".join(s)


        