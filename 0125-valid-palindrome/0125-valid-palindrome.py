class Solution:
    def isPalindrome(self, s: str) -> bool:
        val = str.maketrans("","",string.punctuation)
        text = s.translate(val)
        text = text.upper()
        text = "".join(text.split())
        n = len(text)
        s2 = ""
        for i in range(n-1,-1,-1):
            s2=s2+text[i]
        for j in range(n):
            if text[j] != s2[j]:
                return False
        return True
