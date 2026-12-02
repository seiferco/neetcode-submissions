class Solution:
    def isPalindrome(self, s: str) -> bool:

        # remove anything non Alphanumeric
        clean_text = "".join(char for char in s if char.isalnum())
        clean_text = clean_text.lower()

        l = 0
        r = len(clean_text) - 1

        while l < r:
            if clean_text[l] != clean_text[r]:
                return False
            l += 1
            r -= 1
        
        return True