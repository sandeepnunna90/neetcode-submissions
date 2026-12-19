class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1

        while left < right:
            if not s[left].isalnum():
                left = left + 1
            elif not s[right].isalnum():
                right = right - 1 
            elif s[left].lower() == s[right].lower():
                left = left + 1
                right = right - 1 
            else:
                return False

        return True