class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = [c.lower() for c in s if c.isalnum()]
        print(s)
        left, right = 0, len(s)-1 
        valid_count = 0

        while left < right:
            if s[left] != s[right]:
                # then its not palindrome
                return False
            left += 1 
            right -= 1

        return True
        
            
