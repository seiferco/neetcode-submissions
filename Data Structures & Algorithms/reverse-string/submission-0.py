class Solution:
    def reverseString(self, s: List[str]) -> None:
        l = 0
        r = len(s) - 1
        while l <= r:
            temp = s[l] # n
            s[l] = s[r] # 
            s[r] = temp # 
            
            # [t, e, e, n]

            l += 1
            r -= 1
        
        return s
        