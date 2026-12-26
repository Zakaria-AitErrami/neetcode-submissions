class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()

        cleaned_word = [c for c in s if c.isalnum()]
        s = "".join(cleaned_word)

        length = len(s)

        l, r = 0, length - 1

        while l < r:
            if s[l]!=s[r]:
                return False
            l+=1
            r-=1
        return True
