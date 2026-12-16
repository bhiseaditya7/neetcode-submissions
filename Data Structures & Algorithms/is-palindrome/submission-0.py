class Solution:
    def isPalindrome(self, s: str) -> bool:

        cleaned_lower = "".join(ch.lower() for ch in s if ch.isalnum())

        l=0
        r=len(cleaned_lower)-1


        while l<r:
            if cleaned_lower[l]!=cleaned_lower[r]:
                return False
            l+=1
            r-=1

        return True
        